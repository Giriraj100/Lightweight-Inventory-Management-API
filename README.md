# Lightweight Inventory API

A simple REST API for managing product inventory, built with Flask and SQLite.

## Features
- Create, Read, Update, and Delete (CRUD) products.
- SQLite database for persistent storage.
- Lightweight and easy to set up.

## Prerequisites
- Python 3.x

## Setup

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment:**
   - On Windows: `.\venv\Scripts\activate`
   - On macOS/Linux: `source venv/bin/activate`

3. **Install dependencies:**
   ```bash
   pip install flask
   ```

## Running the Application

Start the server:
```bash
python app.py
```
The API will be available at `http://127.0.0.1:5000`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/products` | Get all products |
| GET | `/products/<id>` | Get a single product by ID |
| POST | `/products` | Create a new product |
| PUT | `/products/<id>` | Update an existing product |
| DELETE | `/products/<id>` | Delete a product |

### Example POST request body:
```json
{
  "name": "Widget",
  "quantity": 100,
  "price": 19.99
}
```

## Running Tests

```bash
python test_app.py
```
