import logging
from datetime import datetime, timezone
from bson import ObjectId
from fastapi import HTTPException, status
from app.database.mongodb import db_instance
from app.core.security import hash_password, verify_password, create_access_token
from app.core.config import settings

logger = logging.getLogger("skillgraph.auth")

def format_user_doc(user_doc: dict) -> dict:
    return {
        "id": str(user_doc.get("_id")),
        "name": user_doc.get("name", ""),
        "email": user_doc.get("email", ""),
        "role": user_doc.get("role", "user"),
        "created_at": user_doc.get("created_at", datetime.now(timezone.utc).isoformat())
    }

async def log_activity(user_id: str, email: str, action: str, details: str = ""):
    if db_instance.db is not None:
        try:
            await db_instance.db["activity_logs"].insert_one({
                "user_id": user_id,
                "email": email,
                "action": action,
                "details": details,
                "timestamp": datetime.now(timezone.utc).isoformat()
            })
        except Exception as e:
            logger.warning(f"Failed to log activity: {e}")

async def seed_admin_user():
    if db_instance.db is None:
        logger.warning("Database unavailable during admin seeding check.")
        return
    
    users_col = db_instance.db["users"]
    admin = await users_col.find_one({"email": settings.ADMIN_EMAIL.lower()})
    
    if not admin:
        hashed_pwd = hash_password(settings.ADMIN_PASSWORD)
        admin_doc = {
            "name": settings.ADMIN_NAME,
            "email": settings.ADMIN_EMAIL.lower(),
            "password_hash": hashed_pwd,
            "role": "admin",
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        res = await users_col.insert_one(admin_doc)
        logger.info(f"Seed Admin created successfully: {settings.ADMIN_EMAIL} (ID: {res.inserted_id})")
        await log_activity(str(res.inserted_id), settings.ADMIN_EMAIL, "SYSTEM_SEED", "Default admin account created")
    else:
        logger.info(f"Admin account verified: {settings.ADMIN_EMAIL}")

async def register_user(name: str, email: str, password: str) -> dict:
    if db_instance.db is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection is not available"
        )
    
    users_col = db_instance.db["users"]
    email_clean = email.lower().strip()
    
    existing = await users_col.find_one({"email": email_clean})
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An account with this email address already exists"
        )
    
    hashed_pwd = hash_password(password)
    new_user = {
        "name": name.strip(),
        "email": email_clean,
        "password_hash": hashed_pwd,
        "role": "user",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    
    res = await users_col.insert_one(new_user)
    user_id = str(res.inserted_id)
    new_user["_id"] = res.inserted_id
    
    # Initialize blank profile
    await db_instance.db["profiles"].insert_one({
        "user_id": user_id,
        "name": name.strip(),
        "email": email_clean,
        "updated_at": datetime.now(timezone.utc).isoformat()
    })
    
    await log_activity(user_id, email_clean, "USER_REGISTER", "New user registered")
    
    token = create_access_token({"sub": user_id, "email": email_clean, "role": "user"})
    formatted_user = format_user_doc(new_user)
    
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": formatted_user
    }

async def authenticate_user(email: str, password: str) -> dict:
    if db_instance.db is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection is not available"
        )
    
    users_col = db_instance.db["users"]
    email_clean = email.lower().strip()
    
    user_doc = await users_col.find_one({"email": email_clean})
    if not user_doc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    if not verify_password(password, user_doc.get("password_hash", "")):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    user_id = str(user_doc.get("_id"))
    role = user_doc.get("role", "user")
    
    token = create_access_token({"sub": user_id, "email": email_clean, "role": role})
    formatted_user = format_user_doc(user_doc)
    
    await log_activity(user_id, email_clean, "USER_LOGIN", f"Logged in with role: {role}")
    
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": formatted_user
    }
