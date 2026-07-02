from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from collections import defaultdict

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY = "ak_pqpuc37omhkif1nu3a8oyja6"
EMAIL = "24f2007256@ds.study.iitm.ac.in"


@app.post("/analytics")
async def analytics(request: Request, x_api_key: str = Header(default=None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

    body = await request.json()
    events = body.get("events", [])

    total_events = len(events)
    users = set()
    revenue = 0.0
    user_totals = defaultdict(float)

    for e in events:
        user = e.get("user")
        amount = e.get("amount", 0)

        if user is not None:
            users.add(user)

        if amount is not None and amount > 0:
            revenue += amount
            if user is not None:
                user_totals[user] += amount

    top_user = max(user_totals, key=user_totals.get) if user_totals else None

    return {
        "email": EMAIL,
        "total_events": total_events,
        "unique_users": len(users),
        "revenue": round(revenue, 2),
        "top_user": top_user,
    }
