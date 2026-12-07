from fastapi import FastAPI,Query,HTTPException
from data import menu_items
from models import MenuItemResponse,MenuItem

app=FastAPI(
    title="Chai Menu API",
    description="Read only menu API for kiosk displays and mobile app"
    )

@app.get("/")
def root():
    return {"message":"Welcome to Chai Menu API"}

@app.get("/menu",response_model=MenuItemResponse)
def get_menu(category:str | None=Query(None,description="Filter menu items by category")):
    if category:
        filtered_items=[item for item in menu_items if item["category"]==category]
        if not filtered_items:
            raise HTTPException(status_code=404,detail="No menu items found for the specified category")
        return MenuItemResponse(count=len(filtered_items),items=filtered_items)
    return MenuItemResponse(count=len(menu_items),items=menu_items)

@app.get("/menu/{item_id}",response_model=MenuItem)
def get_item(item_id:int):
    for item in menu_items:
        if item["id"]==item_id:
            return item
    raise HTTPException(status_code=404,detail=f"Menu item with id {item_id} not found")