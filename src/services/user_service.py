
from schemas.users import UserCreateRequest , UserResponse , UserBase
from repository.user_rep import UserRepository
from fastapi import HTTPException , status
class UserService():
    def __init__(self , user_repo : UserRepository):
        self.repo = user_repo
    async def create_user(self,user_data : UserCreateRequest) -> UserResponse:
        exist_user = await self.repo.check_user_exists(user_data.model_dump(include={'username' , 'email'}))
        if exist_user :
            raise HTTPException(status.HTTP_409_CONFLICT , detail='user already exists')
        user = await self.repo.create_user(user_data.model_dump(by_alias=True , include={'username' , 'email' , 'password'}))
        print(user_data.model_dump(by_alias=True , include={'username' , 'email' , 'password'}))
        return UserResponse.model_validate(user)

    async def get_all_users(self) ->list[UserResponse]:
        items  = await self.repo.get_all_user()
        return[UserResponse.model_validate(item) for item in items]

    async def get_user_by_id(self ,user_id : int) -> UserResponse:
        user =await self.repo.get_user_by_id(user_id)
        if user is None :
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail='User not found ')
        return UserResponse.model_validate(user)
    
   
        





        