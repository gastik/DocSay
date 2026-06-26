from fastapi import APIRouter, HTTPException, Response, status, Request
from pydantic import BaseModel, EmailStr
from database import db
from core.security import verify_password, get_password_hash, create_access_token
from core.config import settings
from datetime import timedelta, datetime, timezone
import secrets
import hashlib
from services.email_service import send_password_reset_email, send_password_changed_email

router = APIRouter()

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class ForgotPassword(BaseModel):
    email: EmailStr

class ResetPassword(BaseModel):
    token: str
    new_password: str

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate, response: Response):
    # Check if user exists
    existing_user = await db.fetchrow("SELECT id FROM users WHERE email = $1", user.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create user
    hashed_password = get_password_hash(user.password)
    new_user_id = await db.fetchval(
        "INSERT INTO users (email, password_hash) VALUES ($1, $2) RETURNING id",
        user.email, hashed_password
    )
    
    # Create JWT and set cookie
    access_token = create_access_token(subject=new_user_id)
    response.set_cookie(
        key="access_token",
        value=f"Bearer {access_token}",
        httponly=True,
        samesite="lax",
        secure=False, # Set to True in production with HTTPS
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )
    
    return {"message": "User registered successfully", "user_id": str(new_user_id)}

@router.post("/login")
async def login(user: UserLogin, response: Response):
    # Fetch user
    db_user = await db.fetchrow("SELECT id, password_hash FROM users WHERE email = $1", user.email)
    if not db_user or not verify_password(user.password, db_user["password_hash"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    
    # Create JWT and set cookie
    access_token = create_access_token(subject=db_user["id"])
    response.set_cookie(
        key="access_token",
        value=f"Bearer {access_token}",
        httponly=True,
        samesite="lax",
        secure=False, # Set to True in production with HTTPS
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )
    
    return {"message": "Login successful"}

@router.post("/logout")
async def logout(response: Response):
    response.delete_cookie(key="access_token")
    return {"message": "Logout successful"}

@router.post("/forgot-password")
async def forgot_password(data: ForgotPassword):
    user = await db.fetchrow("SELECT id FROM users WHERE email = $1", data.email)
    if user:
        # Generate token
        token = secrets.token_urlsafe(32)
        token_hash = hashlib.sha256(token.encode()).hexdigest()
        expires_at = datetime.now(timezone.utc) + timedelta(hours=1)
        
        await db.execute(
            "INSERT INTO password_reset_tokens (user_id, token_hash, expires_at) VALUES ($1, $2, $3)",
            user["id"], token_hash, expires_at
        )
        await send_password_reset_email(data.email, token)
        
    # Always return 200 to prevent email enumeration
    return {"message": "If that email exists, a reset link has been sent."}

@router.post("/reset-password")
async def reset_password(data: ResetPassword):
    token_hash = hashlib.sha256(data.token.encode()).hexdigest()
    
    # Find valid token
    record = await db.fetchrow(
        "SELECT id, user_id FROM password_reset_tokens WHERE token_hash = $1 AND used = FALSE AND expires_at > $2",
        token_hash, datetime.now(timezone.utc)
    )
    
    if not record:
        raise HTTPException(status_code=400, detail="Invalid or expired token")
        
    # Update password
    hashed_password = get_password_hash(data.new_password)
    await db.execute("UPDATE users SET password_hash = $1 WHERE id = $2", hashed_password, record["user_id"])
    await db.execute("UPDATE password_reset_tokens SET used = TRUE WHERE id = $1", record["id"])
    
    # Send confirmation email
    user_email = await db.fetchval("SELECT email FROM users WHERE id = $1", record["user_id"])
    await send_password_changed_email(user_email)
    
    return {"message": "Password has been successfully reset"}

