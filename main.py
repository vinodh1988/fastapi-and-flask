from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import os

app = FastAPI(title="Simple File API", description="API to retrieve and store data in text files")

# Pydantic model for request body
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

# File path for storing data
DATA_FILE = "data.txt"

# Initialize data file if it doesn't exist
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        f.write("")


@app.get("/")
def read_root():
    """Root endpoint"""
    return {"message": "Welcome to Simple File API", "endpoints": {
        "GET /items": "Retrieve all items from text file",
        "POST /items": "Add a new item to text file"
    }}


@app.get("/items")
def get_items():
    """Retrieve all items from the text file"""
    try:
        with open(DATA_FILE, "r") as f:
            content = f.read()
        
        if not content.strip():
            return {"items": [], "message": "No items found"}
        
        lines = content.strip().split("\n")
        items = []
        for line in lines:
            if line.strip():
                items.append(line)
        
        return {"items": items, "count": len(items)}
    except FileNotFoundError:
        return {"items": [], "message": "Data file not found"}


@app.post("/items", status_code=201)
def create_item(item: Item):
            """Add a new item to the text file"""
            try:
                # Format the item data
                item_data = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Name: {item.name}, Description: {item.description}, Price: ${item.price}"
                
                # Append to file
                with open(DATA_FILE, "a") as f:
                    f.write(item_data + "\n")
                
                return {
                    "message": "Item added successfully",
                    "item": {
                        "name": item.name,
                        "description": item.description,
                        "price": item.price
                    }
                }
            except Exception as e:
                return {"error": str(e)}, 500


@app.get("/items/count")
def get_items_count():
    """Get the count of items in the text file"""
    try:
        with open(DATA_FILE, "r") as f:
            lines = f.readlines()
        
        count = len([line for line in lines if line.strip()])
        return {"total_items": count}
    except FileNotFoundError:
        return {"total_items": 0}


@app.delete("/items/clear")
def clear_items():
    """Clear all items from the text file"""
    try:
        with open(DATA_FILE, "w") as f:
            f.write("")
        return {"message": "All items cleared successfully"}
    except Exception as e:
        return {"error": str(e)}, 500
