from fastapi.exception_handlers import http_exception_handler
from fastapi import Request
from .errros import MyAppError
from fastapi.responses import JSONResponse
from errors.errros import UserAlreadyExist , UserNotFound , PostNotFound , UserNameAlreadyToken , UserUpdateError , UserPermissionDenied
from fastapi.exceptions import RequestValidationError 
ERROR_STATUS_CODE={
'UserNotFound' : 404 , 
'UserAlreadyExist' : 409 ,  
'PostNotFound' : 404,
'UserNameAlreadyToken' : 400 , 
'UserUpdateError' : 409 ,
'UserPermissionDenied' : 403
}



async def app_exception_handler(req : Request , exc :MyAppError):
    my_status_code = ERROR_STATUS_CODE.get(str(type(exc).__name__), 500)
    return JSONResponse(
        content={
            'success' : False , 
            'error' :{
                "message": exc.message, 
                "detail" : exc.detail
            }
        } ,
        status_code= my_status_code
    )


async def validaion_exception_handler(req : Request , exc :RequestValidationError):
    user_input = exc['detail']['input']
    message = exc['detail']['msg']
    loc = exc['detail']['loc']
    return JSONResponse(
        content={
            'success' : False , 
            'error' : {
                'message' : message , 
                'detail' : f"your input : {user_input} is wrong in path : {loc}"
            }

        }, 
        status_code=422
    )

