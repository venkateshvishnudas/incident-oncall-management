
from fastapi import Depends, HTTPException

async def get_current_user():
    # Dummy authentication logic
    return {"id": "user_123", "roles": ["user"]}
