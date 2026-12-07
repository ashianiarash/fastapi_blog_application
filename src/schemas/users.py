from pydantic import BaseModel , EmailStr , Field , BeforeValidator , model_validator  , ConfigDict
from datetime import datetime
from typing import Annotated , Optional
def password_is_strong(password : str):
    striped = password.replace(" " ,"")
    if password != striped:
        raise ValueError('your password should not have space')
    if len(password) < 8 :
        raise ValueError('your password must be at least 8 charecter')
    if password.isdigit():
        raise ValueError('your password must include letters or special charecters')
    if password.isalpha():
        raise ValueError('your password must include numbers or special charecters')

    return password


PasswordStr = Annotated[str , BeforeValidator(password_is_strong)]

class UserBase(BaseModel):
    model_config = ConfigDict(extra='forbid')
    email : EmailStr 
    username : str  = Field(... ,min_length=3 , max_length=20 , description='username of the user')

class UserCreateRequest(UserBase):
    password : PasswordStr = Field(serialization_alias='hashed_password')
    confirm_password : str 
    @model_validator(mode='after')
    def check_passwords(self):
        if (self.password != self.confirm_password):
            raise ValueError('passwords are the same')
        return self

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id : int 
    username : str  = Field(... ,min_length=3 , max_length=20 , description='username of the user')
    image_file : str | None
    image_path : str 

class UserPrivateRespoonse(UserResponse):
    email : EmailStr
    created_at : datetime 


class UserCreateResponse(UserResponse):
    message : str
     


