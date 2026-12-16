
from repository.post_repo import PostRepository 
from schemas.posts import PostCreate , PostResponse , PostDeleteResponse , PostUpdateRequest , PostUpdateResponse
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

    async def get_all_posts(self) -> list[PostResponse]:
        posts = await self.repo.get_all_posts()
        return[PostResponse.model_validate(post) for post in posts]

    async def get_post_by_id(self , post_id : int ):
        post = await self.repo.get_post_by_id(post_id=post_id)
        if post is None :
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND , detail='post not found ')

        return PostResponse.model_validate(post)

    async def delete_post(self , post_id : int ):
        post =await self.repo.get_post_by_id(post_id)
        if post is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail=f"post with id :{post_id} not found")
        post = await self.repo.delete_post(post_id=post_id)
        return PostDeleteResponse(id=post.id , title=post.title[:16] , created_at=post.created_at)

    async def update_post(self , post_id : int , user_req : PostUpdateRequest):
        post = await self.repo.get_post_by_id(post_id)
        if post is None :
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND , detail=f'post with id : {post_id} not found')
        to_update =user_req.model_dump()
        updated_post = await self.repo.update_post(post_id=post_id , to_update=to_update)
    
        if updated_post is None :
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND , detail=f'post with id : {post_id} not found')
        return PostUpdateResponse(id=post.id ,title=post.title , content=post.content , author=post.author , updated_at= post.updated_at)
        


        
        
        
        
        



        


    
        