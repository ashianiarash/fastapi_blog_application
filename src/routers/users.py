from fastapi import APIRouter , status , HTTPException
from schemas.users import UserResponse , UserCreate

router = APIRouter() 

@router.post('user/' , response_model=UserResponse , status_code= status.HTTP_201_CREATED)
async def create_user(user : UserCreate):
    
    
    

