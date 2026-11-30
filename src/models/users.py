from sqlalchemy.orm import mapped_column , Mapped , relationship
from database.databse import Base
from sqlalchemy import String 
from .posts import Post
class User(Base):
    __tablename__ ='users'
    id : Mapped[int] = mapped_column(primary_key=True , index=True ,autoincrement=True )
    username : Mapped[str] = mapped_column(String(100),index=True , nullable=False , unique= True)
    email : Mapped[str] = mapped_column(String(255) , index= True , nullable=False , unique=True)
    hashed_password : Mapped[str] = mapped_column(String ,nullable=False)
    image_file = Mapped[str | None] = mapped_column(String , nullable=True , default=None)
    posts = Mapped[list[Post]] = relationship(back_populates='author')
    
    @property 
    def image_path(self):
        if self.image_file:
            return f'/media/profile_pics/{self.imge_file}'
        return '/statics/profile_pics/default.jpg'


