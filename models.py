from pydantic import BaseModel
class MenuItem(BaseModel):
    id:int
    name:str
    category:str
    description:str
    availability:bool

class MenuItemResponse(BaseModel):
    status:str="success"
    count:int
    items:list[MenuItem]