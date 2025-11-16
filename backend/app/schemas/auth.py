"""
Authentication schemas for API request/response validation
"""
from pydantic import BaseModel, Field


class SendOTPRequest(BaseModel):
    """Schema for send OTP request"""
    phone_number: str = Field(..., min_length=10, max_length=15)
    country_code: str = Field(default="+91")


class SendOTPResponse(BaseModel):
    """Schema for send OTP response"""
    message: str
    phone_number: str
    expires_in_minutes: int


class VerifyOTPRequest(BaseModel):
    """Schema for verify OTP request"""
    phone_number: str = Field(..., min_length=10, max_length=15)
    country_code: str = Field(default="+91")
    otp_code: str = Field(..., min_length=4, max_length=6)


class TokenResponse(BaseModel):
    """Schema for token response"""
    access_token: str
    token_type: str = "bearer"
    user: dict


class RefreshTokenRequest(BaseModel):
    """Schema for refresh token request"""
    refresh_token: str
