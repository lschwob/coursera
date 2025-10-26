import httpx
from typing import Optional
from services.supabase_client import get_supabase_admin_client


async def upload_video(file_path: str, user_id: str, course_id: str, video_name: str) -> Optional[str]:
    """Upload a video file to Supabase Storage"""
    try:
        supabase = get_supabase_admin_client()
        
        storage_path = f"{user_id}/{course_id}/videos/{video_name}"
        
        with open(file_path, "rb") as f:
            data = f.read()
            
        result = supabase.storage.from_("course-videos").upload(
            storage_path,
            data,
            file_options={"content-type": "video/mp4"}
        )
        
        if result:
            # Generate signed URL for 24 hours
            url = supabase.storage.from_("course-videos").create_signed_url(
                storage_path,
                60 * 60 * 24  # 24 hours
            )
            return url
    except Exception as e:
        print(f"Error uploading video: {e}")
    return None


async def upload_resource(file_path: str, user_id: str, course_id: str, filename: str) -> Optional[str]:
    """Upload a resource file (notebook, subtitles, etc.) to Supabase Storage"""
    try:
        supabase = get_supabase_admin_client()
        
        storage_path = f"{user_id}/{course_id}/resources/{filename}"
        
        with open(file_path, "rb") as f:
            data = f.read()
        
        result = supabase.storage.from_("course-resources").upload(
            storage_path,
            data
        )
        
        if result:
            # Generate signed URL for 24 hours
            url = supabase.storage.from_("course-resources").create_signed_url(
                storage_path,
                60 * 60 * 24
            )
            return url
    except Exception as e:
        print(f"Error uploading resource: {e}")
    return None
