from fastapi import APIRouter , status , HTTPException
from schemas.users import UserResponse , UserCreateRequest , UserCreateResponse , UserUpdateResponse , UserUpdateRequest , UserDeleteResoponse , UserDeleteRequest 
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

@router.get('/all' , response_model= list[UserResponse] , status_code= status.HTTP_200_OK )
async def get_all_users(user_service : UserService = Depends(get_user_service)):
    users = await user_service.get_all_users()
    return users

@router.put('/{user_id}' , response_model=UserUpdateResponse ,)
async def update_user(user_id : int , user_req : UserUpdateRequest ,user_service : UserService = Depends(get_user_service) ):
    updated_user=await user_service.update_user(user_id , user_req)
    user_dict = updated_user.model_dump()
    user_res = UserUpdateResponse(**user_dict , message='Your Profile Updated succesfully')
    return user_res


@router.delete('/{user_id}' , response_model= UserDeleteResoponse , status_code= status.HTTP_200_OK)
async def delete_user(user_id: int  , user_req : UserDeleteRequest , user_sevrvice : UserService = Depends(get_user_service)):
    user = await user_sevrvice.delete_user(user_id= user_id,user = user_req)
    user_dict =user.model_dump()
    return UserDeleteResoponse(message=f"user with ID :{user_dict['id']} , username : {user_dict['username']} has been deleted ")




    



    

    

        

    
    
    

