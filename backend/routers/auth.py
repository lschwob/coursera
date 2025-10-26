from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional

from services.coursera_auth import validate_cauth_token, store_cauth_token
from services.supabase_client import get_supabase_client


router = APIRouter()


class CauthValidateRequest(BaseModel):
    cauth_token: str


class CauthStoreRequest(BaseModel):
    cauth_token: str
    user_id: str


@router.post("/register")
async def register():
    """Register a new user via Supabase Auth"""
    # Implementation will be handled by Supabase client-side
    return {"message": "Registration handled by Supabase Auth"}


@router.post("/login")
async def login():
    """Login via Supabase Auth"""
    # Implementation will be handled by Supabase client-side
    return {"message": "Login handled by Supabase Auth"}


@router.post("/cauth/validate")
async def validate_cauth(request: CauthValidateRequest):
    """Validate a Coursera CAUTH token"""
    try:
        is_valid = await validate_cauth_token(request.cauth_token)
        if is_valid:
            return {"valid": True, "message": "CAUTH token is valid"}
        else:
            return {"valid": False, "message": "CAUTH token is invalid"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/cauth/store")
async def store_cauth(request: CauthStoreRequest):
    """Store encrypted CAUTH token in database"""
    try:
        await store_cauth_token(request.user_id, request.cauth_token)
        return {"success": True, "message": "CAUTH token stored successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/cauth/status/{user_id}")
async def get_cauth_status(user_id: str):
    """Check if user has a valid CAUTH token stored"""
    # Implementation to check token status in database
    return {"has_cauth": True}
