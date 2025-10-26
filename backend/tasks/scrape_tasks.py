import os
from celery import Task
from tasks.celery_app import celery_app
from services.coursera_scraper import get_course_details, download_video, download_subtitles
from services.coursera_auth import get_user_cauth
from services.storage_service import upload_video, upload_resource
from services.supabase_client import get_supabase_admin_client
import asyncio


class CustomTask(Task):
    """Custom task class with retry logic"""
    autoretry_for = (Exception,)
    retry_kwargs = {"max_retries": 3, "countdown": 60}


@celery_app.task(bind=True, base=CustomTask)
def scrape_course_task(self, course_id: str, course_name: str, user_id: str):
    """Main task to scrape a Coursera course"""
    # Run async code in sync context
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    try:
        result = loop.run_until_complete(_scrape_course_async(
            self, course_id, course_name, user_id
        ))
        return result
    finally:
        loop.close()


async def _scrape_course_async(task, course_id: str, course_name: str, user_id: str):
    """Async implementation of the scraping logic"""
    try:
        # Update task state
        task.update_state(state="PROGRESS", meta={"step": "authenticating", "progress": 0})
        
        # Get user's CAUTH token
        cauth_token = await get_user_cauth(user_id)
        if not cauth_token:
            raise Exception("No CAUTH token found for user")
        
        # Update task state
        task.update_state(state="PROGRESS", meta={"step": "getting_course_details", "progress": 25})
        
        # Get course details
        course_details = await get_course_details(course_id, cauth_token)
        
        # Update task state
        task.update_state(state="PROGRESS", meta={"step": "downloading_content", "progress": 50})
        
        # Download course content (videos, subtitles, notebooks, quizzes)
        downloaded_content = []
        
        # Store job in database
        supabase = get_supabase_admin_client()
        supabase.table("scrape_jobs").upsert({
            "id": task.request.id,
            "user_id": user_id,
            "course_id": course_id,
            "status": "running",
            "progress": 50,
            "step": "downloading_content"
        }).execute()
        
        # This is a simplified version - full implementation would parse course structure
        for module in course_details.get("modules", []):
            for item in module.get("items", []):
                if item.get("type") == "video":
                    # Download video
                    video_path = f"downloads/{user_id}/{course_id}/{item['id']}.mp4"
                    os.makedirs(os.path.dirname(video_path), exist_ok=True)
                    
                    success = await download_video(
                        item["url"],
                        video_path,
                        cauth_token
                    )
                    
                    if success:
                        # Upload to Supabase
                        storage_url = await upload_video(
                            video_path,
                            user_id,
                            course_id,
                            f"{item['id']}.mp4"
                        )
                        downloaded_content.append(storage_url)
                
                elif item.get("type") == "quiz":
                    # Parse quiz
                    quiz_data = {}
                    # Store quiz in database
                    supabase.table("quizzes").insert({
                        "user_id": user_id,
                        "course_id": course_id,
                        "quiz_id": item["id"],
                        "quiz_data": quiz_data
                    }).execute()
        
        # Update task state
        task.update_state(state="PROGRESS", meta={"step": "completed", "progress": 100})
        
        # Update job status
        supabase.table("scrape_jobs").update({
            "status": "completed",
            "progress": 100,
            "step": "completed",
            "result": {"downloaded_content": downloaded_content}
        }).eq("id", task.request.id).execute()
        
        return {
            "status": "completed",
            "course_id": course_id,
            "downloaded_content": downloaded_content
        }
        
    except Exception as e:
        task.update_state(
            state="FAILURE",
            meta={"error": str(e)}
        )
        
        # Update job status in database
        supabase = get_supabase_admin_client()
        supabase.table("scrape_jobs").update({
            "status": "failed",
            "error": str(e)
        }).eq("id", task.request.id).execute()
        
        raise