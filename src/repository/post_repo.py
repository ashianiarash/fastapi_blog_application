from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from models.posts import Post
from models.users import User
from fastapi import Depends
from database.databse import get_db
from sqlalchemy.orm import selectinload
class PostRepository():
    def __init__(self ,db :AsyncSession):
        self.db = db 

    async def create_post(self, post : dict ) -> Post| None:
        user_res = await self.get_user(user_id=post['user_id'])
        if user_res[0] :
            new_post = Post(**post)
            self.db.add(new_post)
            await self.db.commit()
            await self.db.refresh(new_post ,attribute_names=['author'])
            return new_post 
        else :
            return  None       
    

    async def get_user(self , user_id : int ) -> tuple[bool , User | None]:
        result = await self.db.execute(select(User).where(User.id == user_id))
        existing = result.scalar_one_or_none()
        return (True, existing) if existing else (False, None)

    async def get_all_posts(self):
     result = await self.db.execute(select(Post).options(selectinload(Post.author)).order_by(Post.id))
     posts = result.scalars().all()
    
     return posts 


    async def get_post_by_id(self , post_id : int ) -> Post | None:
        result = await self.db.execute(select(Post).options(selectinload(Post.author)).where(Post.id == post_id))
        post = result.scalar_one_or_none()
        return post

    async def delete_post(self , post_id: int):
        post = await self.get_post_by_id(post_id=post_id)
        try :
            await self.db.delete(post)
            await self.db.commit()
            return post 
        except Exception as e :
            await self.db.rollback()
            raise RuntimeError("something went wrong during deleting the post") from e 
        

    async def update_post(self , post_id : int , to_update : dict ):
        post = await self.get_post_by_id(post_id)
        if post is None : 
            return None 
        for field , value in to_update.items():
            if  value is not None :
                setattr(post , field , value)
        await self.db.commit()
        await self.db.refresh(post)
        return post

        
        
        
