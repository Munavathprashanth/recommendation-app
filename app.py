import streamlit as st
import pandas as pd

data = {
    "Product": ["Pizza Combo","Burger Meal","Headphones","Tshirt"],
    "Category": ["Food","Food","Electronics","Fashion"],
    "Price": [400,250,900,600]
}

df = pd.DataFrame(data)

st.title("Smart Recommendation System")

interest = st.selectbox(
    "Select Interest",
    ["Food","Electronics","Fashion"]
)

budget = st.number_input("Enter Budget", min_value=0)

if st.button("Find Products"):

    result = df[
        (df["Category"] == interest) &
        (df["Price"] <= budget)
    ]

    if result.empty:
        st.write("No products found")
    else:
        st.write(result)
