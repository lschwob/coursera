import pytest
from services.coursera_scraper import list_user_courses


@pytest.mark.asyncio
async def test_list_user_courses():
    """Test listing user courses"""
    # This test requires a valid CAUTH token
    # In a real scenario, you would mock the HTTP request
    token = "test_token"
    courses = await list_user_courses(token)
    assert isinstance(courses, list)
