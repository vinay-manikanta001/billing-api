from pydantic import BaseModel,EmailStr,Field

class UserRegisterSchema(BaseModel):
    name:str = Field(min_length=2,max_length=120)
    email:EmailStr
    password:str = Field(min_length=8,max_length=128)

class UserResponseSchema(BaseModel):
    id:int
    name:str
    email:EmailStr

class UserLoginSchema(BaseModel):
    email:str
    password:str

class ForgotPasswordSchema(BaseModel):
    email:EmailStr

class ResetPasswordSchema(BaseModel):
    token:str
    new_password:str = Field(min_length=8,max_length=128)