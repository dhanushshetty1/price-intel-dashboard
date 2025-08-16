import streamlit as st
from data_collector import collect_prices, save_prices, load_history

st.set_page_config(page_title="Price Intelligence Dashboard", page_icon="💰", layout="wide")

st.title("📊 E-Commerce Price Intelligence Dashboard")
st.write("Compare product prices across Amazon, Flipkart, and Croma in real-time and track trends.")

# ------------------ Inputs ------------------
product_name = st.text_input("Enter product name", "iPhone 14 128GB")

flipkart_url = st.text_input("Flipkart Product URL (optional)",
    "https://www.flipkart.com/apple-iphone-14-blue-128-gb/p/itm2c09062f94a8f")

amazon_url = st.text_input("Amazon Product URL (optional)",
    "https://www.amazon.in/dp/B0BDK62PDX")

croma_url = st.text_input("Croma Product URL (optional)",
    "https://www.croma.com/apple-iphone-14-128gb-blue/p/261924")

product_image_url = st.text_input("Product Image URL (optional)",
    "https://m.media-amazon.com/images/I/61cwywLZR-L._SX679_.jpg")

# ------------------ Main Action ------------------
if st.button("Check Prices"):
    with st.spinner("Fetching prices..."):
        df = collect_prices(product_name, flipkart_url, amazon_url, croma_url)

    if not df.empty:
        st.success("Here are the latest prices:")

        # Layout: price table + product image
        col1, col2 = st.columns([2, 1])
        with col1:
            st.dataframe(df)
        with col2:
            st.image(product_image_url, caption=product_name, width=200)

        # Save results
        save_prices(df)

        # ------------------ Insights ------------------
        min_price = df["Price"].min()
        max_price = df["Price"].max()
        best_deal = df.loc[df["Price"].idxmin()]

        st.subheader("💡 Insights")
        col1, col2, col3 = st.columns(3)
        col1.metric("Lowest Price", f"₹{min_price:,}", f"{best_deal['Platform']}")
        col2.metric("Highest Price", f"₹{max_price:,}")
        col3.metric("Price Gap", f"₹{max_price - min_price:,}",
                    f"{((max_price - min_price)/max_price)*100:.1f}%")

        st.markdown(
            f"<h4 style='color:green'>Best Deal: {best_deal['Platform']} at ₹{min_price:,}</h4>",
            unsafe_allow_html=True
        )

        # ------------------ Historical Trend ------------------
        st.subheader("📈 Price Trends")
        history = load_history()
        if not history.empty:
            chart_data = history.pivot_table(index="Timestamp", columns="Platform", values="Price")
            st.line_chart(chart_data)
    else:
        st.error("Could not fetch any prices.")
