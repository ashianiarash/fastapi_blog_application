
class MyAppError(Exception):

    def __init__(self, message : str ='sorry come back later something went wrong' , detail : str ='Unexpected error happend'):
        self.message = message ,
        self.detail = detail 
        super().__init__(message)
    


class UserNotFound(MyAppError):
    def __init__(self,message ,user_id):
        detail = f'Sorry ,user with id : {user_id} do not exist'
        super().__init__(message=message , detail=detail)
        self.user_id = user_id 


class UserAlreadyExist(MyAppError):
    def __init__(self,message , user_id):
        detail = f'user with ID {user_id} is already exist'
        super().__init__(message=message , detail=detail)
        self.user_id = user_id 


class UserNameAlreadyToken(MyAppError):
    def __init__(self , message : str , username : str):
        detail = f'username : {username} had token '
        super().__init__(message=message , detail=detail)
        self.token_username = username 

class UserUpdateError(MyAppError):
    def __init__(self , message : str , user_id):
        detail = f"update fail for user_id {user_id}"
        super().__init__(message=message , detail=detail)
        self.user_id = user_id

class UserPermissionDenied(MyAppError):
    def __init__(self , message , user_id ):
        detail = f"permission denied for this user {user_id}"
        super().__init__(message=message , detail=detail)
        self.user_id = user_id

class PostNotFound(MyAppError):
    def __init__(self, message , post_id):
        detail = f'post with id {post_id} did not found'
        super().__init__(message=message , detail= detail)
        self.post_id = post_id 

post = PostNotFound(message='abcd' , post_id=5)
print(type(post).__name__)