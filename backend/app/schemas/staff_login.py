from pydantic import BaseModel

class StaffLogin(BaseModel):
    username: str
    password: str