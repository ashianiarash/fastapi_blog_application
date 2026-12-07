from fastapi import APIRouter , status , HTTPException
from schemas.users import UserResponse , UserCreateRequest , UserCreateResponse
from sqlalchemy.ext.asyncio import  AsyncSession
from fastapi import Depends
from database.databse import get_db
from repository.user_rep import UserRepository
from services.user_service import UserService


router = APIRouter(prefix="/user") 


def get_user_service(db : AsyncSession = Depends(get_db)):
    user_repo = UserRepository(db)
    user_service = UserService(user_repo)
    return user_service
    

@router.post('/create-account' , response_model=UserCreateResponse , status_code= status.HTTP_201_CREATED )
async def create_user(user_req : UserCreateRequest , user_service : UserService = Depends(get_user_service)):
    user = await user_service.create_user(user_req)
    user_res = user.model_dump()
    return UserCreateResponse(**user_res , message='Welcome  Your Account Created Sucessfully')



    

    
    
    

