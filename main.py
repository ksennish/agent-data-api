from fastapi import FastAPI, HTTPException, Query
from sheets import get_all_records, find_by_field

app = FastAPI(title="Agent Data API", version="1.0")

# --- Health check ---
@app.get("/health")
def health():
    return {"status": "ok"}

# --- Get all customers ---
@app.get("/customers")
def list_customers():
    records = get_all_records()
    return {"customers": records, "count": len(records)}

# --- Look up a single customer ---
@app.get("/customer")
def get_customer(id: str = Query(None), name: str = Query(None)):
    if id:
        customer = find_by_field("customer_id", id)
    elif name:
        customer = find_by_field("name", name)
    else:
        raise HTTPException(status_code=400, detail="Provide 'id' or 'name' query param")

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    return customer

# --- Get customers by status ---
@app.get("/customers/status/{status}")
def customers_by_status(status: str):
    all_records = get_all_records()
    filtered = [r for r in all_records if r.get("status", "").lower() == status.lower()]
    return {"customers": filtered, "count": len(filtered)}