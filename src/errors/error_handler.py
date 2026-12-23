
class MyAppError(Exception):
    status_code= 400
    detail =''


class UserNotFound(MyAppError):
    status_code = 404 
    detail = ''
