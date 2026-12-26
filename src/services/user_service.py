
from schemas.users import UserCreateRequest , UserResponse ,UserUpdateRequest , UserDeleteRequest
from repository.user_rep import UserRepository
from errors.errros import UserNotFound , UserAlreadyExist , UserNameAlreadyToken,  UserUpdateError , UserPermissionDenied
class UserService():
    def __init__(self , user_repo : UserRepository):
        self.repo = user_repo

    async def create_user(self,user_data : UserCreateRequest) -> UserResponse:
        exist_user = await self.repo.check_user_exists(user_data.model_dump(include={'username' , 'email'}))
        
        if exist_user is not None:

            raise UserAlreadyExist(message='User already exist',user_id=exist_user.id)
        
        user = await self.repo.create_user(user_data.model_dump(by_alias=True , include={'username' , 'email' , 'password'}))
        print(user_data.model_dump(by_alias=True , include={'username' , 'email' , 'password'}))
        return UserResponse.model_validate(user)

    async def get_all_users(self) ->list[UserResponse]:
        items  = await self.repo.get_all_user()
        return[UserResponse.model_validate(item) for item in items]

    async def get_user_by_id(self ,user_id : int) -> UserResponse:
        user =await self.repo.get_user_by_id(user_id)
        if user is None :

            raise UserNotFound(message='User not found' , user_id=user_id)
        
        return UserResponse.model_validate(user)

    async def update_user(self , user_id : int  , update_req : UserUpdateRequest) -> UserResponse: 
        user = await self.repo.get_user_by_id(user_id)
        if user is None :
          raise UserNotFound(message='User not found ' , user_id=user_id)     
        try:
            to_update =update_req.model_dump()
            exist_user = await self.repo.get_user_by_username(to_update['username'])
            if exist_user is not None :
                raise UserNameAlreadyToken(message= 'Sorry , this username is already token , try another one...' , username=exist_user.username)
            updated_user = await self.repo.update_user( to_update=to_update , user_id=user_id)
            if updated_user is None :
                raise UserUpdateError(message='Sorry , can not update user', user_id=user_id)
        except Exception as e:
            print("Original error:", repr(e))
            raise
    
        return UserResponse.model_validate(updated_user)

    async def delete_user(self ,user_id : int , user : UserDeleteRequest):
       user_db = await self.repo.get_user_by_id(user_id)
       if user_db is None :
           raise UserNotFound(message='User not found' , user_id=user_id)
       if user.username.lower() != user_db.username.lower():
           raise UserPermissionDenied(message='Sorry ,you are not allowed')
       
       deleted_user = await self.repo.delete_user(user_id)
       return UserResponse.model_validate(deleted_user)

    

        
           






        