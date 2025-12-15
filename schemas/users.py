from pydantic import BaseModel, Field

class UserTable(BaseModel):
    name : str
    email : str
    phone : str = Field(min_length=10, max_length=10)
    password : str

