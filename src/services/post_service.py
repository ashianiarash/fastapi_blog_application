
from repository.post_repo import PostRepository 
from schemas.posts import PostCreate , PostResponse 
from fastapi import HTTPException , status
class PostService():
    def __init__(self , repo :PostRepository ):
        self.repo = repo 

    async def create_post(self , post : PostCreate ):
        post_dict = post.model_dump()
        print(post_dict)
        post_res = await self.repo.create_post(post=post_dict)
        if post_res is None : 
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND , detail='we can not found user')
        else :
            return PostResponse.model_validate(post_res)

    async def get_all_posts(self):
        posts = await self.repo.get_all_posts()
        return[PostResponse.model_validate(post) for post in posts]

    async def get_post_by_id(self , post_id : int ):
        post = await self.repo.get_post_by_id(post_id=post_id)
        if post is None :
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND , detail='post not found ')

        return PostResponse.model_validate(post)
        





        


    
        