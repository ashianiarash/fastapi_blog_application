from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from repository.post_repo import PostRepository 
from repository.user_rep import UserRepository 
from services.post_service import PostService 
from services.user_service import UserService
from database.databse import get_db

def get_post_service(db : AsyncSession = Depends(get_db)):
    repo = PostRepository(db=db)
    service = PostService(repo=repo)
    return  service


def get_user_service(db : AsyncSession = Depends(get_db)):
    user_repo = UserRepository(db)
    user_service = UserService(user_repo)
    return user_service
    