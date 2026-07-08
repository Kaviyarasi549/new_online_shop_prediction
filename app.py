import streamlit as st
import pickle
import numpy as np


# Load trained model

with open("random_forest_return_model.pkl","rb") as file:
    model = pickle.load(file)


# Title

st.title("Online Shopping Return Prediction")

st.write(
    "Predict whether customer will return the product or not"
)


# User Inputs


age = st.number_input(
    "Customer Age",
    min_value=10,
    max_value=100
)


product_category = st.selectbox(
    "Product Category",
    [
        "Electronics",
        "Beauty",
        "Home",
        "Grocery",
        "Fashion"
    ]
)


price = st.number_input(
    "Product Price"
)


discount = st.number_input(
    "Discount Percentage"
)


payment_method = st.selectbox(
    "Payment Method",
    [
        "Wallet",
        "COD",
        "Card",
        "UPI"
    ]
)


delivery_days = st.number_input(
    "Delivery Days"
)


previous_returns = st.number_input(
    "Previous Returns"
)



# Encoding (same as training)

category_encode = {

    "Electronics":0,
    "Beauty":1,
    "Home":2,
    "Grocery":3,
    "Fashion":4

}



payment_encode = {

    "Wallet":0,
    "COD":1,
    "Card":2,
    "UPI":3

}



# Prediction


if st.button("Predict"):


    input_data = np.array([

        [
            age,
            category_encode[product_category],
            price,
            discount,
            payment_encode[payment_method],
            delivery_days,
            previous_returns
        ]

    ])


    prediction = model.predict(input_data)



    if prediction[0] == 1:

        st.error(
            "Customer will Return the Product"
        )


    else:

        st.success(
            "Customer will Not Return the Product"
        )
