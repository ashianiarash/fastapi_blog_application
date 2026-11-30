from database.databse  import Base
from sqlalchemy.orm import Mapped , mapped_column , relationship 
from sqlalchemy import String ,Integer , DateTime , func ,ForeignKey
from datetime import datetime 
from .users import User
class Post(Base):
    __tablename__ ='posts'
    id : Mapped[int] = mapped_column(Integer , primary_key=True , autoincrement=True , index=True)
    title : Mapped[str] = mapped_column(String(255), index=True , nullable=False)
    content : Mapped[str] = mapped_column(String , )
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at : Mapped[datetime] = mapped_column(DateTime(timezone=True) , server_onupdate=func.now())

    user_id : Mapped[int] = mapped_column(ForeignKey('users.id') , nullable=False ,index=True)

    auther : Mapped[User] = relationship(back_populates='posts')