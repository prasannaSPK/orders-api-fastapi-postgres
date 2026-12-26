def test_payment_failure_returns_503(monkeypatch):
    async def always_fails():
        raise ConnectionError()
    monkeypatch.setattr("main.charge_with_retry", always_fails)
    paid = client.post("/orders", json={"item": "pizza", "quantity": 1}).json()["id"]
    assert client.post(f"/orders/{paid}/pay").status_code == 503
