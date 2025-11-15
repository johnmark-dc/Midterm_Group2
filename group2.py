from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional, List
from enum import Enum

app = FastAPI(title="Campus Coffee Orders API", version="1.0.0")

# In-memory storage (replace with database in production)
orders_db = []
next_id = 1


class Size(str, Enum):
    small = "small"
    medium = "medium"
    large = "large"


class Status(str, Enum):
    queued = "queued"
    brewing = "brewing"
    ready = "ready"
    picked_up = "picked_up"


class OrderCreate(BaseModel):
    customer: str
    drink: str
    size: Size
    notes: Optional[List[str]] = None


class OrderUpdate(BaseModel):
    customer: str
    drink: str
    size: Size
    notes: Optional[List[str]] = None
    status: Status


class Order(BaseModel):
    id: int
    customer: str
    drink: str
    size: Size
    notes: Optional[List[str]] = None
    status: Status = Status.queued


@app.post("/orders", status_code=201, response_model=Order)
def create_order(order: OrderCreate):
    """Create a new order"""
    global next_id
    
    new_order = Order(
        id=next_id,
        customer=order.customer,
        drink=order.drink,
        size=order.size,
        notes=order.notes,
        status=Status.queued
    )
    
    orders_db.append(new_order)
    next_id += 1
    
    return new_order


@app.get("/orders", response_model=List[Order])
def list_orders(
    status: Optional[Status] = Query(None, description="Filter by status"),
    skip: int = Query(0, ge=0, description="Number of orders to skip"),
    limit: int = Query(5, ge=1, le=100, description="Maximum number of orders to return")
):
    """List orders with optional filtering and pagination"""
    filtered_orders = orders_db
    
    if status:
        filtered_orders = [order for order in filtered_orders if order.status == status]
    
    # Apply pagination
    paginated_orders = filtered_orders[skip:skip + limit]
    
    return paginated_orders


@app.get("/orders/{order_id}", response_model=Order)
def get_order(order_id: int):
    """Get a specific order by ID"""
    for order in orders_db:
        if order.id == order_id:
            return order
    
    raise HTTPException(status_code=404, detail="Order not found")


@app.put("/orders/{order_id}", response_model=Order)
def update_order(order_id: int, order_update: OrderUpdate):
    """Replace the whole order (full update)"""
    for i, order in enumerate(orders_db):
        if order.id == order_id:
            updated_order = Order(
                id=order_id,
                customer=order_update.customer,
                drink=order_update.drink,
                size=order_update.size,
                notes=order_update.notes,
                status=order_update.status
            )
            orders_db[i] = updated_order
            return updated_order
    
    raise HTTPException(status_code=404, detail="Order not found")


@app.delete("/orders/{order_id}", status_code=204)
def delete_order(order_id: int):
    """Delete an order"""
    for i, order in enumerate(orders_db):
        if order.id == order_id:
            orders_db.pop(i)
            return None
    
    raise HTTPException(status_code=404, detail="Order not found")

