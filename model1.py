
from pydantic import BaseModel

class Studnet(BaseModel):
    id:int
    name:str
    course:str
    course_code:int
    
    