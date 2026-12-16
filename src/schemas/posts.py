from pydantic import BaseModel , Field , ConfigDict 
from .users import UserResponse
from datetime import datetime
class PostBase(BaseModel):
    title : str  = Field(... , max_length=100 , min_length=3 )
    content : str  = Field(... , max_length=100 , min_length=5)


class PostCreate(PostBase):
    model_config = ConfigDict(extra='forbid')
    user_id : int

class PostUpdate(BaseModel):
    title : str | None = Field(... , max_length=100,min_length=3 )
    content : str|None  = Field(... , max_length=100 , min_length=5)
    

class PostResponse(PostBase):
    model_config = ConfigDict(from_attributes=True ,extra='ignore')
    id : int 
    author : UserResponse 

class PostDeleteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True ,extra='ignore')
    message : str |None = None
    id : int 
    title : str = Field(max_length=16)
    created_at : datetime 

class PostUpdateResponse(PostResponse):
    message : str | None = None 
    updated_at : datetime 

class PostUpdateRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    title : str | None = None 
    content : str |None = None 

