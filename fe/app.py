import streamlit as st
import requests
import pandas as pd

# S_URL = "http://127.0.0.1:8000"
S_URL ="https://finance-advisor-zt9d.onrender.com/"

stock_tab, news_tab, invest_tab = st.tabs(
    [
        "📈 Stock Tool",
        "📰 News Tool",
        "💰 Investment Calculator"
    ]
)

# ==================================
# STOCK TOOL
# ==================================

with stock_tab:

    st.title("📈 Stock Price Tool")

    symbol = st.text_input(
        "Enter Stock Symbol",
        placeholder="AAPL"
    )

    if st.button("Get Stock Price"):

        res = requests.post(
            f"{S_URL}/stock_tool_calling",
            params={
                "symbol": symbol
            }
        )

        data = res.json()

        if "Global Quote" in data:

            quote = data["Global Quote"]

            st.success("Stock Data Retrieved")

            st.write("Symbol:", quote.get("01. symbol"))
            st.write("Price:", quote.get("05. price"))
            st.write("High:", quote.get("03. high"))
            st.write("Low:", quote.get("04. low"))

        else:
            st.error("No data found")


# ==================================
# NEWS TOOL
# ==================================

with news_tab:

    st.title("📰 Financial News Search")
    question = st.text_input(
        "Search News"
    )
    if st.button("Get News"):

        res = requests.post(
            f"{S_URL}/news_tool_calling",
            params={
                "question": question
            }
        )

        data = res.json()

        results = data.get("results", [])

        if len(results) == 0:
            st.warning("No news found")

        for news in results:

            st.subheader(news.get("title", "No Title"))

            st.write(news.get("content", "No Content"))

            st.write("🔗", news.get("url", ""))

            st.markdown("---")


# ==================================
# INVESTMENT CALCULATOR
# ==================================

with invest_tab:

    st.title("💰 Investment Calculator")

    amount = st.number_input(
        "Investment Amount",
        min_value=0.0
    )

    rate = st.number_input(
        "Interest Rate (%)",
        min_value=0.0
    )

    years = st.number_input(
        "Years",
        min_value=1
    )

    if st.button("Calculate Future Value"):

        res = requests.post(
            f"{S_URL}/investment_tool_calling",
            params={
                "amount": amount,
                "rate": rate,
                "years": years
            }
        )

        result = res.json()

        st.success(
            f"Future Value = ₹{result['Future Value']}"
        )

        df = pd.DataFrame(
            [result]
        )

        st.dataframe(df)
