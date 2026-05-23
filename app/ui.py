import streamlit as st
import requests

st.set_page_config(page_title="Dynamic Pricing Engine", layout="centered")

st.title("💰 Dynamic Pricing Engine")

st.write("Enter product details to get recommended price")

# Inputs
sales = st.slider("Sales", 0, 100, 20)
inventory = st.slider("Inventory", 0, 100, 40)

# Button
if st.button("Get Price"):
    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json={
                "sales": sales,
                "inventory": inventory
            }
        )

        result = response.json()

        st.success(f"Recommended Price: {result['recommended_price']}")

    except Exception as e:
        st.error(f"Error connecting to API: {e}")