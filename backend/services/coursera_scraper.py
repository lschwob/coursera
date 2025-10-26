import httpx
import json
from typing import List, Dict, Any
from bs4 import BeautifulSoup


async def list_user_courses(cauth_token: str) -> List[Dict[str, Any]]:
    """List all courses for a user using CAUTH token"""
    cookies = {"CAUTH": cauth_token}
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                "https://www.coursera.org/api/memberships.v1",
                cookies=cookies,
                headers=headers,
                timeout=30
            )
            response.raise_for_status()
            
            data = response.json()
            courses = []
            
            for membership in data.get("elements", []):
                course_data = membership.get("id")
                course_name = membership.get("name", "Unknown Course")
                
                if course_data:
                    courses.append({
                        "id": course_data.split("~")[-1] if "~" in course_data else course_data,
                        "name": course_name,
                        "full_id": course_data
                    })
            
            return courses
        except Exception as e:
            print(f"Error listing courses: {e}")
            return []


async def get_course_details(course_id: str, cauth_token: str) -> Dict[str, Any]:
    """Get detailed information about a course"""
    cookies = {"CAUTH": cauth_token}
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    async with httpx.AsyncClient() as client:
        try:
            # Get course syllabus
            response = await client.get(
                f"https://www.coursera.org/api/onDemandCourseMaterials.v1/{course_id}",
                cookies=cookies,
                headers=headers,
                timeout=30
            )
            response.raise_for_status()
            
            return response.json()
        except Exception as e:
            print(f"Error getting course details: {e}")
            return {}


async def download_video(video_url: str, output_path: str, cauth_token: str) -> bool:
    """Download a video file"""
    cookies = {"CAUTH": cauth_token}
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    async with httpx.AsyncClient() as client:
        try:
            async with client.stream("GET", video_url, cookies=cookies, headers=headers) as response:
                response.raise_for_status()
                
                with open(output_path, "wb") as f:
                    async for chunk in response.aiter_bytes(chunk_size=8192):
                        f.write(chunk)
            
            return True
        except Exception as e:
            print(f"Error downloading video: {e}")
            return False


async def download_subtitles(subtitle_url: str, output_path: str, cauth_token: str) -> bool:
    """Download subtitles"""
    cookies = {"CAUTH": cauth_token}
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(subtitle_url, cookies=cookies, headers=headers)
            response.raise_for_status()
            
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(response.text)
            
            return True
        except Exception as e:
            print(f"Error downloading subtitles: {e}")
            return False
