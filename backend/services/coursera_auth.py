import httpx
from cryptography.fernet import Fernet
from typing import Optional
from config import settings


def get_encryption_key() -> Fernet:
    """Get Fernet encryption key"""
    return Fernet(settings.ENCRYPTION_KEY)


async def validate_cauth_token(cauth_token: str) -> bool:
    """Validate a Coursera CAUTH token by making a test request"""
    try:
        cookies = {"CAUTH": cauth_token}
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        
        async with httpx.AsyncClient() as client:
            # Test endpoint to validate CAUTH
            response = await client.get(
                "https://www.coursera.org/api/memberships.v1",
                cookies=cookies,
                headers=headers,
                timeout=10
            )
            
            # If we get a valid response, token is valid
            return response.status_code == 200
    except Exception:
        return False


def encrypt_cauth_token(cauth_token: str) -> str:
    """Encrypt a CAUTH token"""
    f = get_encryption_key()
    encrypted_token = f.encrypt(cauth_token.encode())
    return encrypted_token.decode()


def decrypt_cauth_token(encrypted_token: str) -> str:
    """Decrypt a CAUTH token"""
    f = get_encryption_key()
    decrypted_token = f.decrypt(encrypted_token.encode())
    return decrypted_token.decode()


async def store_cauth_token(user_id: str, cauth_token: str):
    """Store encrypted CAUTH token in database"""
    from services.supabase_client import get_supabase_admin_client
    
    encrypted = encrypt_cauth_token(cauth_token)
    
    supabase = get_supabase_admin_client()
    
    # Upsert token in cauth_tokens table
    supabase.table("cauth_tokens").upsert({
        "user_id": user_id,
        "encrypted_token": encrypted,
        "created_at": "now()"
    }).execute()


async def get_user_cauth(user_id: str) -> Optional[str]:
    """Retrieve and decrypt user's CAUTH token"""
    from services.supabase_client import get_supabase_admin_client
    
    supabase = get_supabase_admin_client()
    
    result = supabase.table("cauth_tokens").select("*").eq("user_id", user_id).execute()
    
    if result.data and len(result.data) > 0:
        encrypted_token = result.data[0]["encrypted_token"]
        return decrypt_cauth_token(encrypted_token)
    
    return None
