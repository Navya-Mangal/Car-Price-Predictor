import streamlit as st
import pickle
import numpy as np

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Car Price Predictor",
    page_icon="🚗",
    layout="centered"
)

# ---------------- LOAD MODEL ----------------

model = pickle.load(open('car_price_model.pkl', 'rb'))

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

h1 {
    text-align: center;
    color: white;
}

.stButton>button {
    width: 100%;
    background-color: #ff4b4b;
    color: white;
    font-size: 18px;
    border-radius: 10px;
    height: 3em;
    border: none;
}

.stButton>button:hover {
    background-color: #ff1e1e;
    color: white;
}

.result-box {
    background-color: #1e3a2f;
    padding: 20px;
    border-radius: 10px;
    font-size: 24px;
    color: #7CFC00;
    text-align: center;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------

st.title("🚗 Car Price Predictor")

st.write("### Predict the estimated resale price of your car")

st.divider()

# ---------------- INPUTS ----------------

col1, col2 = st.columns(2)

with col1:

    year = st.number_input(
        "Car Year",
        min_value=1990,
        max_value=2025,
        step=1,
        value=2018
    )

    km_driven = st.number_input(
        "Kilometers Driven",
        min_value=0,
        step=1000,
        value=50000
    )

    mileage = st.number_input(
        "Mileage",
        min_value=0.0,
        value=18.0
    )

    engine = st.number_input(
        "Engine (CC)",
        min_value=500,
        step=100,
        value=1200
    )

    max_power = st.number_input(
        "Max Power",
        min_value=20.0,
        value=80.0
    )

    seats = st.number_input(
        "Seats",
        min_value=2,
        max_value=10,
        step=1,
        value=5
    )

with col2:

    fuel = st.selectbox(
        "Fuel Type",
        ["Diesel", "Petrol", "LPG"]
    )

    seller_type = st.selectbox(
        "Seller Type",
        ["Individual", "Trustmark Dealer"]
    )

    transmission = st.selectbox(
        "Transmission",
        ["Manual", "Automatic"]
    )

    owner = st.selectbox(
        "Owner Type",
        [
            "First Owner",
            "Second Owner",
            "Third Owner",
            "Fourth & Above Owner",
            "Test Drive Car"
        ]
    )

# ---------------- ENCODING ----------------

fuel_diesel = 1 if fuel == "Diesel" else 0
fuel_lpg = 1 if fuel == "LPG" else 0
fuel_petrol = 1 if fuel == "Petrol" else 0

seller_type_individual = 1 if seller_type == "Individual" else 0
seller_type_trustmark = 1 if seller_type == "Trustmark Dealer" else 0

transmission_manual = 1 if transmission == "Manual" else 0

owner_fourth = 1 if owner == "Fourth & Above Owner" else 0
owner_second = 1 if owner == "Second Owner" else 0
owner_test = 1 if owner == "Test Drive Car" else 0
owner_third = 1 if owner == "Third Owner" else 0

# ---------------- PREDICTION ----------------

if st.button("Predict Price"):

    features = np.array([[
        year,
        km_driven,
        mileage,
        engine,
        max_power,
        seats,
        fuel_diesel,
        fuel_lpg,
        fuel_petrol,
        seller_type_individual,
        seller_type_trustmark,
        transmission_manual,
        owner_fourth,
        owner_second,
        owner_test,
        owner_third
    ]])

    prediction = model.predict(features)

    st.markdown(
        f"""
        <div class="result-box">
            💰 Estimated Car Price <br><br>
            ₹ {prediction[0]:,.0f}
        </div>
        """,
        unsafe_allow_html=True
    )
#     st.markdown("---")
# st.write("Made with ❤️ by Navya")

# import streamlit as st
# import pickle
# import numpy as np

# # Load model
# model = pickle.load(open('car_price_model.pkl', 'rb'))

# # Title
# st.title("Car Price Predictor")

# # Inputs
# year = st.number_input("Car Year")

# km_driven = st.number_input("Kilometers Driven")

# mileage = st.number_input("Mileage")

# engine = st.number_input("Engine")

# max_power = st.number_input("Max Power")

# seats = st.number_input("Seats")

# fuel_diesel = st.selectbox("Diesel Fuel?", [0,1])

# fuel_lpg = st.selectbox("LPG Fuel?", [0,1])

# fuel_petrol = st.selectbox("Petrol Fuel?", [0,1])

# seller_type_individual = st.selectbox("Individual Seller?", [0,1])

# seller_type_trustmark = st.selectbox("Trustmark Dealer?", [0,1])

# transmission_manual = st.selectbox("Manual Transmission?", [0,1])

# owner_fourth = st.selectbox("Fourth Owner?", [0,1])

# owner_second = st.selectbox("Second Owner?", [0,1])

# owner_test = st.selectbox("Test Drive Car?", [0,1])

# owner_third = st.selectbox("Third Owner?", [0,1])

# # Prediction button
# if st.button("Predict Price"):

#     features = np.array([[
#         year,
#         km_driven,
#         mileage,
#         engine,
#         max_power,
#         seats,
#         fuel_diesel,
#         fuel_lpg,
#         fuel_petrol,
#         seller_type_individual,
#         seller_type_trustmark,
#         transmission_manual,
#         owner_fourth,
#         owner_second,
#         owner_test,
#         owner_third
#     ]])

#     prediction = model.predict(features)

#     st.success(f"Predicted Car Price: ₹ {int(prediction[0])}")