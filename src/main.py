from fastapi import FastAPI , Request
from fastapi.responses import JSONResponse 
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from routers import users

app =FastAPI(title='FastAPI Blog Application') 

app.mount('/static' ,StaticFiles(directory='static') , name='static')

tempalates = Jinja2Templates(directory='templates')


app.include_router(users.router)


@app.get("/health-check")
async def health_check():
    return JSONResponse("this endpoint is OK")

@app.get('/')
async def home(request : Request):
    return tempalates.TemplateResponse(request , 'home.html' )