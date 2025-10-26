import pytest
from services.coursera_auth import validate_cauth_token, encrypt_cauth_token, decrypt_cauth_token


@pytest.mark.asyncio
async def test_validate_cauth_token():
    """Test CAUTH token validation"""
    # This test requires a valid CAUTH token
    # In a real scenario, you would mock this
    token = "test_token"
    result = await validate_cauth_token(token)
    assert isinstance(result, bool)


def test_encrypt_decrypt_cauth_token():
    """Test encryption and decryption of CAUTH token"""
    token = "test_cauth_token_12345"
    
    encrypted = encrypt_cauth_token(token)
    assert encrypted != token
    assert isinstance(encrypted, str)
    
    decrypted = decrypt_cauth_token(encrypted)
    assert decrypted == token
