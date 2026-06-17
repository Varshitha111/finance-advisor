from fastapi import FastAPI, Query
from dotenv import load_dotenv
from tavily import TavilyClient
import requests
import os

load_dotenv()

app = FastAPI()

ALPHA_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

# -------------------------
# STOCK TOOL
# -------------------------

@app.post("/stock_tool_calling")
def stock_tool_calling(
    symbol: str = Query(...)
):

    url = (
        f"https://www.alphavantage.co/query?"
        f"function=GLOBAL_QUOTE"
        f"&symbol={symbol}"
        f"&apikey={ALPHA_KEY}"
    )

    res = requests.get(url)

    return res.json()


# -------------------------
# NEWS TOOL
# -------------------------

@app.post("/news_tool_calling")
def news_tool_calling(
    question: str = Query(...)
):

    result = client.search(
        query=question,
        max_results=5
    )

    return result


# -------------------------
# INVESTMENT TOOL
# -------------------------

@app.post("/investment_tool_calling")
def investment_tool_calling(
    amount: float = Query(...),
    rate: float = Query(...),
    years: int = Query(...)
):

    future_value = amount * ((1 + rate / 100) ** years)

    return {
        "Investment Amount": amount,
        "Interest Rate": rate,
        "Years": years,
        "Future Value": round(future_value, 2)
    }