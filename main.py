import streamlit as st
from prediction_helper import predict_price, train_and_save_model

st.set_page_config(page_title="💻 Laptop Price Predictor", layout="centered")

st.title("💻 Laptop Price Prediction App")
st.write("Enter the laptop specifications below to predict its price.")

# --- Sidebar Training (Optional) ---
st.sidebar.header("🔧 Train Model (optional)")
data_path = st.sidebar.text_input("Path to your Excel dataset (with Price column):", "data.xlsx")
if st.sidebar.button("Train & Save Model"):
    with st.spinner("Training model..."):
        train_and_save_model(data_path)
    st.sidebar.success("✅ Model trained and saved successfully!")

# --- Input Fields ---
col1, col2 = st.columns(2)
with col1:
    ram = st.number_input("RAM (GB)", 2, 128, 8)
    storage = st.number_input("Storage (GB)", 128, 4096, 512)
    cpu_speed = st.number_input("CPU Speed (GHz)", 1.0, 5.5, 2.5)
    gpu_benchmark = st.number_input("GPU Benchmark Score", 500, 30000, 4500)
    battery = st.number_input("Battery Life (hours)", 1, 24, 8)

with col2:
    screen = st.number_input("Screen Size (inches)", 10.0, 20.0, 15.6)
    weight = st.number_input("Weight (kg)", 0.5, 5.0, 1.8)
    brand_score = st.number_input("Brand Popularity Score", 1, 10, 7)
    resolution = st.number_input("Resolution Score", 1, 10, 8)
    build = st.number_input("Build Quality Score", 1, 10, 9)

# --- Prediction Button ---
if st.button("💰 Predict Price"):
    input_data = {
        "RAM_GB": ram,
        "Storage_GB": storage,
        "CPU_Speed_GHz": cpu_speed,
        "GPU_Benchmark": gpu_benchmark,
        "Battery_Life_Hours": battery,
        "Screen_Size_Inches": screen,
        "Weight_Kg": weight,
        "Brand_Popularity_Score": brand_score,
        "Resolution_Score": resolution,
        "Build_Quality_Score": build
    }

    with st.spinner("Predicting..."):
        price = predict_price(input_data)

    st.success(f"💸 **Predicted Laptop Price:** ₹{price:,.2f}")
