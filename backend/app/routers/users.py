from fastapi import APIRouter, Depends, HTTPException, status
from app.database import get_database
from app.schemas.user import UserResponse, UserUpdate
from app.utils.dependencies import get_current_user
from app.utils.security import get_password_hash
from datetime import datetime

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(
    current_user: UserResponse = Depends(get_current_user)
):
    """Get current user profile"""
    return current_user


@router.put("/me", response_model=UserResponse)
async def update_user_profile(
    user_update: UserUpdate,
    current_user: UserResponse = Depends(get_current_user)
):
    """Update current user profile"""
    db = get_database()
    
    update_data = {}
    if user_update.email:
        # Check if email is already taken by another user
        existing = await db.users.find_one({
            "email": user_update.email,
            "_id": {"$ne": current_user.id}
        })
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already in use"
            )
        update_data["email"] = user_update.email
    
    if user_update.full_name:
        update_data["full_name"] = user_update.full_name
    
    if user_update.password:
        update_data["hashed_password"] = get_password_hash(user_update.password)
    
    if update_data:
        update_data["updated_at"] = datetime.utcnow()
        await db.users.update_one(
            {"_id": current_user.id},
            {"$set": update_data}
        )
    
    # Fetch updated user
    updated_user = await db.users.find_one({"_id": current_user.id})
    updated_user["_id"] = str(updated_user["_id"])
    
    return UserResponse(**updated_user)


@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user_account(
    current_user: UserResponse = Depends(get_current_user)
):
    """Delete current user account"""
    db = get_database()
    
    # Delete user's todos
    await db.todos.delete_many({"user_id": current_user.id})
    
    # Delete user
    await db.users.delete_one({"_id": current_user.id})
    
    return None