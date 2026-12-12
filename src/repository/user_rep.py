from sqlalchemy.ext.asyncio import AsyncSession
from models.users import User
from sqlalchemy import select , or_

class UserRepository():
    def __init__(self , db : AsyncSession):
        self.db =db 

    async def check_user_exists(self , user: dict ) -> bool:
        existing_user = await self.db.execute(select(User).where(  or_(
                User.username == user['username'],
                User.email == user['email']
            )))
        return existing_user.scalar_one_or_none() is not None 



    async def create_user(self,user :dict ) ->  User:
            new_user = User(**user)
            self.db.add(new_user)
            await self.db.commit()
            await self.db.refresh(new_user)
            return new_user
         
    async def get_user_by_email(self , email : str) -> tuple[bool , User]:
        result =await self.db.execute((select(User).where(User.emaill == email)))
        user = result.scalar_one_or_none()
        return (user is not None , user ) 
    

    async def update_user(self , to_update: dict , user_id : int)-> User | None:
        result =  await self.db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if user is None: 
            return None
        for field , value in to_update.items():
            setattr(user , field , value)
        await self.db.commit()        
        await self.db.refresh(user)
        return user

    async def get_user_by_id(self , id : int ) -> None | User:
        result =await self.db.execute(select(User).where(User.id == id))
        user = result.scalar_one_or_none()
        return user 

    async def get_all_user(self) -> list :
        result = await self.db.execute(select(User).order_by(User.id))
        users = result.scalars().all()    
        return users 

    async def delete_user(self , user_id : int):
        user = await self.get_user_by_id(user_id)
        try:
            await self.db.delete(user)
            await self.db.commit()
            return user

        except Exception as e:
            await self.db.rollback()
            raise RuntimeError(
            "Something went wrong while deleting user from database"
             ) from e
        
    async def get_user_by_username(self , username : str) -> None | User :
        result = await self.db.execute(select(User).where(User.username  == username))
        user =result.scalar_one_or_none()
        return user 


