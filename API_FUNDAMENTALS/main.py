from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str

items = []

@app.get("/")
def root():
    return {"HELLO":"WORLD"}

@app.post("/items")
def create_item(item: Item):
    items.append(item.name)
    return {"message": f"Item {item.name} added"}

@app.get("/items/{item_id}")
def get_item(item_id:int):
    if item_id < len(items):
        item = items[item_id]
        return item
    else:
        raise HTTPException(status_code=404, detail="Item not found")
