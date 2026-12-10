from pydantic import BaseModel


class TaskCreate(BaseModel):
  title: str
  done: bool = False


class TaskUpdate(BaseModel):
  title: str | None = None
  done: bool | None = None


class Task(TaskCreate):
  id: int
  priority: int | None = None

from pydantic import BaseModel, EmailStr, field_validator


class UserCreate(BaseModel):
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def password_fits_bcrypt(cls, value: str) -> str:
        if len(value.encode()) > 72:
            raise ValueError("Password is longer than 72 bytes")
        return value


class UserOut(BaseModel):
    id: int
    email: EmailStr

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"