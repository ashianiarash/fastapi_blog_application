from fastapi import FastAPI , Request , Depends
from fastapi.responses import JSONResponse 
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from routers import users , posts
from dependencies.dependency import get_post_service
from services.post_service import PostService
from errors.errros import MyAppError
from errors.errors_handlers import app_exception_handler , validaion_exception_handler
from fastapi.exceptions import RequestValidationError
app =FastAPI(title='FastAPI Blog Application') 

app.mount('/static' ,StaticFiles(directory='static') , name='static')

tempalates = Jinja2Templates(directory='templates')

app.add_exception_handler(MyAppError, app_exception_handler)
app.add_exception_handler(RequestValidationError , validaion_exception_handler)
app.include_router(users.router)
app.include_router(posts.router)


@app.get("/health-check")
async def health_check():
    return JSONResponse("this endpoint is OK")

@app.get('/', include_in_schema=False)
async def home(request : Request):
    return tempalates.TemplateResponse(request , 'home.html' )

@app.get('/post' ,include_in_schema=False )
async def get_post(request : Request , post_service :PostService = Depends(get_post_service)):
    posts_res = await post_service.get_all_posts()
    posts = [item.model_dump()  for item in posts_res]
    print(posts)

    return tempalates.TemplateResponse(request, 'post.html' ,{"posts" : posts}  )