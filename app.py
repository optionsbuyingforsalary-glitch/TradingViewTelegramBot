from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
import os
import requests

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
SECRET = os.getenv("WEBHOOK_SECRET")

app = FastAPI()

class TradingViewAlert(BaseModel):
    secret: str
    symbol: str
    action: str
    price: str

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    requests.post(url, json=payload)

@app.post("/webhook")
async def webhook(data: TradingViewAlert):

    if data.secret != SECRET:
        return {"status": "Unauthorized"}

    message = f"""
📈 TradingView Alert

Symbol : {data.symbol}
Action : {data.action}
Price : {data.price}
"""

    send_telegram(message)

    return {"status": "success"}