from fastapi import APIRouter , status , Depends
from schemas.posts import PostCreate , PostResponse , PostDeleteResponse , PostUpdateResponse , PostUpdateRequest
from services.post_service import PostService
from dependencies.dependency import  get_post_service

router =APIRouter(prefix='/api')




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
    
@router.delete('/post/{post_id}' , response_model=PostDeleteResponse , status_code= status.HTTP_200_OK )
async def delete_post(post_id : int , post_service : PostService = Depends(get_post_service)):
    post = await post_service.delete_post(post_id)
    post.message =f'Your Post with id : {post.id} , create date : {post.created_at} deleted sucessfully'
    print(post.model_dump_json())
    return post

@router.put('post/{post_id}' , response_model=PostUpdateResponse)
async def update_post(post_id :int ,user_req :PostUpdateRequest, post_service: PostService = Depends(get_post_service) ):
    post = await post_service.update_post(post_id=post_id , user_req = user_req)
    post.message = f'the post with id : {post_id} updated sucessfully'
    return post

    


