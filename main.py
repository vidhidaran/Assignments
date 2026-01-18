from fastapi import FastAPI

app = FastAPI()

# In-memory list to store expense data
# Each expense is represented as a dictionary
expenses = [
    {"item": "Laptop", "amount": 55000},
    {"item": "Cloud Hosting", "amount": 2500},
    {"item": "Domain Name", "amount": 800}
]

@app.get("/total-expenses")
def get_total_expenses():
    # Logic: Iterate through the list and sum the 'amount' values
    total_sum = sum(expense["amount"] for expense in expenses)
    
    return {
        "total_sum": total_sum,
        "count": len(expenses),
        "status": "success"
    }
