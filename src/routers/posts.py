from fastapi import APIRouter , status , Depends
from schemas.posts import PostCreate , PostResponse 
from sqlalchemy.ext.asyncio import AsyncSession
from database.databse import get_db
from repository.post_repo import PostRepository
from services.post_service import PostService


router =APIRouter(prefix='/api')

def get_post_service(db : AsyncSession = Depends(get_db)):
    repo = PostRepository(db=db)
    service = PostService(repo=repo)
    return  service



@router.post('/post' , response_model=PostResponse, status_code = status.HTTP_201_CREATED)
async def create_post(post :PostCreate , post_service : PostService = Depends(get_post_service)):
    post_res = await post_service.create_post(post)
    return post_res 

@router.get('/posts' , response_model=list[PostResponse], status_code= status.HTTP_200_OK)
async def get_all_posts(post_service : PostService = Depends(get_post_service)):
    posts = await post_service.get_all_posts()
    return posts

@router.get('/post/{post_id}' , response_model=PostResponse , status_code= status.HTTP_200_OK)
async def get_post(post_id : int  , post_service : PostService = Depends(get_post_service)):
    post = await post_service.get_post_by_id(post_id)
    return post
    

