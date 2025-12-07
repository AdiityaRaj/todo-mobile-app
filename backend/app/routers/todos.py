from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from bson import ObjectId
from app.database import get_database
from app.schemas.todo import TodoCreate, TodoUpdate, TodoResponse
from app.schemas.user import UserResponse
from app.utils.dependencies import get_current_user
from datetime import datetime

router = APIRouter(prefix="/todos", tags=["Todos"])


@router.post("", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
async def create_todo(
    todo: TodoCreate,
    current_user: UserResponse = Depends(get_current_user)
):
    """Create a new todo"""
    db = get_database()
    
    todo_dict = {
        "title": todo.title,
        "description": todo.description,
        "completed": todo.completed,
        "user_id": current_user.id,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    
    result = await db.todos.insert_one(todo_dict)
    todo_dict["_id"] = str(result.inserted_id)
    
    return TodoResponse(**todo_dict)


@router.get("", response_model=List[TodoResponse])
async def get_todos(
    completed: Optional[bool] = Query(None, description="Filter by completion status"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(100, ge=1, le=100, description="Number of items to return"),
    current_user: UserResponse = Depends(get_current_user)
):
    """Get all todos for current user"""
    db = get_database()
    
    query = {"user_id": current_user.id}
    if completed is not None:
        query["completed"] = completed
    
    cursor = db.todos.find(query).sort("created_at", -1).skip(skip).limit(limit)
    todos = await cursor.to_list(length=limit)
    
    for todo in todos:
        todo["_id"] = str(todo["_id"])
    
    return [TodoResponse(**todo) for todo in todos]


@router.get("/{todo_id}", response_model=TodoResponse)
async def get_todo(
    todo_id: str,
    current_user: UserResponse = Depends(get_current_user)
):
    """Get a specific todo"""
    db = get_database()
    
    if not ObjectId.is_valid(todo_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid todo ID"
        )
    
    todo = await db.todos.find_one({
        "_id": ObjectId(todo_id),
        "user_id": current_user.id
    })
    
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    
    todo["_id"] = str(todo["_id"])
    return TodoResponse(**todo)


@router.put("/{todo_id}", response_model=TodoResponse)
async def update_todo(
    todo_id: str,
    todo_update: TodoUpdate,
    current_user: UserResponse = Depends(get_current_user)
):
    """Update a todo"""
    db = get_database()
    
    if not ObjectId.is_valid(todo_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid todo ID"
        )
    
    # Check if todo exists and belongs to user
    existing_todo = await db.todos.find_one({
        "_id": ObjectId(todo_id),
        "user_id": current_user.id
    })
    
    if not existing_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    
    # Prepare update data
    update_data = {}
    if todo_update.title is not None:
        update_data["title"] = todo_update.title
    if todo_update.description is not None:
        update_data["description"] = todo_update.description
    if todo_update.completed is not None:
        update_data["completed"] = todo_update.completed
    
    if update_data:
        update_data["updated_at"] = datetime.utcnow()
        await db.todos.update_one(
            {"_id": ObjectId(todo_id)},
            {"$set": update_data}
        )
    
    # Fetch updated todo
    updated_todo = await db.todos.find_one({"_id": ObjectId(todo_id)})
    updated_todo["_id"] = str(updated_todo["_id"])
    
    return TodoResponse(**updated_todo)


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(
    todo_id: str,
    current_user: UserResponse = Depends(get_current_user)
):
    """Delete a todo"""
    db = get_database()
    
    if not ObjectId.is_valid(todo_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid todo ID"
        )
    
    result = await db.todos.delete_one({
        "_id": ObjectId(todo_id),
        "user_id": current_user.id
    })
    
    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    
    return None


@router.get("/stats/summary", response_model=dict)
async def get_todo_stats(
    current_user: UserResponse = Depends(get_current_user)
):
    """Get todo statistics for current user"""
    db = get_database()
    
    total = await db.todos.count_documents({"user_id": current_user.id})
    completed = await db.todos.count_documents({
        "user_id": current_user.id,
        "completed": True
    })
    pending = total - completed
    
    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "completion_rate": round((completed / total * 100) if total > 0 else 0, 2)
    }