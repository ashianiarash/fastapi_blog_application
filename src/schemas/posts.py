from pydantic import BaseModel , Field
from .users import UserResponse
class PostBase(BaseModel):
    title : str  = Field(... , max_length=100 , min_length=3 )
    content : str  = Field(... , max_length=100 , min_length=5)


class PostCreate(PostBase):
    user_id : int

class PostUpdate(BaseModel):
    title : str | None = Field(... , max_length=100,min_length=3 )
    content : str|None  = Field(... , max_length=100 , min_length=5)
    

class PostResponse(PostBase):
    id : int 
    author : UserResponse 


