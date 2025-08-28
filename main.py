import streamlit as st
import pandas as pd
import os
from datetime import datetime

# ------------------------
# File to store data
# ------------------------
DATA_FILE = "appointments.csv"

# Load or create CSV
if os.path.exists(DATA_FILE):
    df = pd.read_csv(DATA_FILE)
else:
    df = pd.DataFrame(columns=[
        "ID", "Name", "Age", "Gender", "Phone",
        "Camp Date", "Time Slot", "Symptoms",
        "Native Place", "Dialect", "Festival",
        "Proverb/Story", "Created At"
    ])
    df.to_csv(DATA_FILE, index=False)

# ------------------------
# Helper Functions
# ------------------------
def generate_id(name, phone):
    """Generate a unique appointment ID"""
    return f"{name[:2].upper()}{str(phone)[-4:]}{datetime.now().strftime('%H%M%S')}"

def save_appointment(data):
    """Save appointment to CSV"""
    global df
    df = pd.concat([df, pd.DataFrame([data])], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)

# ------------------------
# Streamlit App Config
# ------------------------
st.set_page_config(page_title="Medical Camp Assistant", page_icon="🌿", layout="centered")

st.title("🌿 Medical Camp Appointment & Telugu Heritage Assistant")

# Sidebar Menu
menu = st.sidebar.radio(
    "📌 Menu", 
    ["Home", "Book Appointment", "Check Appointment Status"]
)

# ------------------------
# Home Page
# ------------------------
if menu == "Home":
    st.subheader("Welcome 👋")
    st.write("""
    This assistant helps you:
    - 📝 Book medical camp appointments
    - 🔍 Check your appointment status
    - 🌸 Contribute to Telugu cultural heritage
    """)
    st.info("👉 Use the sidebar to navigate")

# ------------------------
# Book Appointment Page
# ------------------------
elif menu == "Book Appointment":
    st.subheader("📝 Book Your Appointment")

    with st.form("appointment_form", clear_on_submit=True):
        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=0, max_value=120, step=1)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        phone = st.text_input("Phone Number")
        camp_date = st.date_input("Select Camp Date")
        time_slot = st.selectbox(
            "Preferred Time Slot",
            ["9:00-10:00", "10:00-11:00", "11:00-12:00", "2:00-3:00", "3:00-4:00"]
        )
        symptoms = st.text_area("Symptoms / Reason for Visit")

        st.markdown("---")
        st.markdown("### 🌸 Telugu Heritage Section (Optional)")
        native_place = st.text_input("Native Place / Village")
        dialect = st.selectbox("Telugu Dialect", ["Coastal", "Rayalaseema", "Telangana", "Other"])
        festival = st.text_input("Which Telugu festival do you celebrate the most?")
        proverb = st.text_area("Share a Telugu Proverb, Folk Song, or Story")

        submitted = st.form_submit_button("Submit Appointment ✅")

        if submitted:
            if not name or not phone:
                st.error("⚠️ Name and Phone are required!")
            else:
                appointment_id = generate_id(name, phone)
                new_data = {
                    "ID": appointment_id,
                    "Name": name,
                    "Age": age,
                    "Gender": gender,
                    "Phone": phone,
                    "Camp Date": camp_date,
                    "Time Slot": time_slot,
                    "Symptoms": symptoms,
                    "Native Place": native_place,
                    "Dialect": dialect,
                    "Festival": festival,
                    "Proverb/Story": proverb,
                    "Created At": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                save_appointment(new_data)
                st.success(f"✅ Appointment booked successfully! Your Appointment ID is **{appointment_id}**")

# ------------------------
# Check Appointment Status Page
# ------------------------
elif menu == "Check Appointment Status":
    st.subheader("🔍 Check Your Appointment")

    search_id = st.text_input("Enter Appointment ID or Phone Number")

    if st.button("Search"):
        results = df[(df["ID"].astype(str) == search_id) | (df["Phone"].astype(str) == search_id)]

        if results.empty:
            st.error("❌ No appointment found! Please check your ID or phone number.")
        else:
            st.success("✅ Appointment Found")
            st.table(results.drop(columns=["Created At"]))
