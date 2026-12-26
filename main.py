from payment import charge_with_retry

paid = set()

@app.post("/orders/{order_id}/pay")
async def pay_order(order_id: int):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Order not found")
    if order_id in paid:                      # don't charge twice
        return {"id": order_id, "status": "paid"}
    try:
        await charge_with_retry()
    except (TimeoutError, ConnectionError):
        raise HTTPException(status_code=503, detail="Payment unavailable")
    paid.add(order_id)
    return {"id": order_id, "status": "paid"}