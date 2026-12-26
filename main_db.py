import os
import psycopg
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

URL = os.environ["DATABASE_URL"]
app = FastAPI()

with psycopg.connect(URL) as conn:
    conn.execute("CREATE TABLE IF NOT EXISTS orders (id SERIAL PRIMARY KEY, item TEXT, quantity INT)")


class Order(BaseModel):
    item: str = Field(min_length=1)
    quantity: int = Field(gt=0)


@app.post("/orders", status_code=201)
def create_order(order: Order):
    with psycopg.connect(URL) as conn:
        row = conn.execute(
            "INSERT INTO orders (item, quantity) VALUES (%s, %s) RETURNING id",
            (order.item, order.quantity)).fetchone()
    return {"id": row[0], **order.model_dump()}


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    with psycopg.connect(URL) as conn:
        row = conn.execute("SELECT item, quantity FROM orders WHERE id = %s", (order_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"id": order_id, "item": row[0], "quantity": row[1]}
