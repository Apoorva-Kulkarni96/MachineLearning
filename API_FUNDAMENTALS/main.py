from fastapi import FastAPI, HTTPException

app = FastAPI()

items = []

@app.get("/")
def root():
    return {"HELLO":"WORLD"}

@app.post("/items")
def create_item(item):
    items.append(item) 
    return item

@app.get("items/{item_id}")
def get_item(item_id):
    if item_id < len(items):
        item = items[item_id]
        return items
    else:
        return HTTPException(status_code=404, detail="Item not found")
