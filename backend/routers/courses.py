from fastapi import APIRouter, HTTPException
from typing import List


router = APIRouter()


@router.get("/")
async def list_courses(user_id: str):
    """List all available Coursera courses for a user"""
    from services.coursera_scraper import list_user_courses
    from services.coursera_auth import get_user_cauth
    
    try:
        cauth_token = await get_user_cauth(user_id)
        courses = await list_user_courses(cauth_token)
        return {"courses": courses}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{course_id}")
async def get_course_details(course_id: str):
    """Get detailed information about a course"""
    return {"course_id": course_id, "details": "TBD"}
