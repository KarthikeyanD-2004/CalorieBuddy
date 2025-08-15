import streamlit as st
import pandas as pd
from PIL import Image
import datetime
import os

# Load food dataset
food_data = pd.read_csv("food_calories.csv")
# Normalize Food names to lowercase for matching
food_data["Food"] = food_data["Food"].str.lower().str.strip()

# Session state for meal history
if "meal_history" not in st.session_state:
    st.session_state.meal_history = []

st.title("🍽 CalorieBuddy – Food Calorie Estimator")

# Input fields
food_name = st.text_input("Enter food name (e.g., Apple, Pizza):")
uploaded_image = st.file_uploader("Or upload food image", type=["jpg", "jpeg", "png"])

if uploaded_image:
    image = Image.open(uploaded_image)
    st.image(image, caption="Uploaded Food", use_container_width=True)

    # Auto-detect food name from file name (demo)
    if not food_name.strip():
        guessed_name = os.path.splitext(uploaded_image.name)[0].lower().replace(" ", "")
        # Only use guessed_name if it contains letters (avoid generic filenames)
        if any(c.isalpha() for c in guessed_name):
            food_name = guessed_name
            st.info(f"Detected food from image filename: **{food_name}**")
        else:
            st.warning("Unable to detect food from generic filename. Please type food name manually.")

# Button to estimate calories
if st.button("Estimate Calories"):
    if food_name.strip():
        # Normalize input for matching
        search_name = food_name.lower().strip()
        match = food_data[food_data["Food"] == search_name]
        if not match.empty:
            calories = float(match.iloc[0]["Calories"])
            st.success(f"Estimated Calories for '{food_name}': {calories} kcal")

            # Save to history with date as string
            st.session_state.meal_history.append({
                "Date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Food": food_name.title(),
                "Calories": calories
            })
        else:
            st.error(f"'{food_name}' not found in dataset. Please check spelling or add it to CSV.")
    else:
        st.error("Please enter a food name or upload an image.")

# Show meal history and allow CSV download
if st.session_state.meal_history:
    st.subheader("📜 Meal History")
    df_history = pd.DataFrame(st.session_state.meal_history)

    # Ensure date stays as string for CSV
    df_history["Date"] = df_history["Date"].astype(str)

    st.dataframe(df_history, use_container_width=True)

    # CSV download
    csv = df_history.to_csv(index=False).encode('utf-8')
    st.download_button(
        "Download CSV",
        csv,
        "meal_history.csv",
        "text/csv"
    )

