from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from tasks.scrape_tasks import scrape_course_task


router = APIRouter()


class ScrapeCourseRequest(BaseModel):
    course_id: str
    course_name: str
    user_id: str


@router.post("/course")
async def start_scrape(request: ScrapeCourseRequest):
    """Start scraping a Coursera course"""
    try:
        # Launch Celery task
        task = scrape_course_task.delay(
            request.course_id,
            request.course_name,
            request.user_id
        )
        return {"job_id": task.id, "status": "started"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/progress/{job_id}")
async def get_progress(job_id: str):
    """Get scraping progress for a job"""
    from tasks.scrape_tasks import celery_app
    task = celery_app.AsyncResult(job_id)
    
    return {
        "job_id": job_id,
        "status": task.status,
        "result": task.result if task.ready() else None
    }


@router.get("/history/{user_id}")
async def get_scrape_history(user_id: str):
    """Get scraping history for a user"""
    # Implementation to fetch from database
    return {"jobs": []}


@router.delete("/cancel/{job_id}")
async def cancel_scrape(job_id: str):
    """Cancel a running scraping job"""
    from tasks.scrape_tasks import celery_app
    celery_app.control.revoke(job_id, terminate=True)
    return {"cancelled": True}
