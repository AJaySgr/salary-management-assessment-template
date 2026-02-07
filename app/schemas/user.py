from pydantic import BaseModel, EmailStr, StringConstraints,constr 
from typing_extensions import Annotated

PasswordStr = Annotated[str, constr(min_length=6, max_length=72)]

class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: PasswordStr


class UserOut(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: str

    model_config = {
        "from_attributes": True
    }


