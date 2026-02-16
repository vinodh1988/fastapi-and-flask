# Simple FastAPI File Storage

A basic FastAPI application that stores and retrieves data from a text file.

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the API

Start the server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## Endpoints

### 1. Root Endpoint
- **GET** `/`
- Returns welcome message and available endpoints

### 2. Get All Items
- **GET** `/items`
- Retrieves all items stored in the text file
- **Response:** List of items with count

### 3. Create New Item
- **POST** `/items`
- Stores a new item in the text file
- **Request Body:**
```json
{
  "name": "Item Name",
  "description": "Item Description",
  "price": 9.99
}
```

### 4. Get Items Count
- **GET** `/items/count`
- Returns the total number of items in the text file

### 5. Clear All Items
- **DELETE** `/items/clear`
- Clears all items from the text file

## Example Usage

### Using curl:

**GET all items:**
```bash
curl http://localhost:8000/items
```

**POST a new item:**
```bash
curl -X POST http://localhost:8000/items \
  -H "Content-Type: application/json" \
  -d '{"name": "Laptop", "description": "Dell XPS", "price": 999.99}'
```

**GET items count:**
```bash
curl http://localhost:8000/items/count
```

**DELETE all items:**
```bash
curl -X DELETE http://localhost:8000/items/clear
```

### Using Python requests:

```python
import requests

# GET all items
response = requests.get("http://localhost:8000/items")
print(response.json())

# POST a new item
item = {
    "name": "Phone",
    "description": "iPhone 15",
    "price": 799.99
}
response = requests.post("http://localhost:8000/items", json=item)
print(response.json())
```

## Interactive API Documentation

Once the server is running, visit:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## Data Storage

All items are stored in `data.txt` file with timestamps. Each line represents one item entry.
