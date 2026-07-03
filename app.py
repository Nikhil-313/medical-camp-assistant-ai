"""
MediRepo - AI-Powered Medical Camp Assistant & Telugu Heritage Preservation

A comprehensive Streamlit application that combines medical appointment management with
AI-driven symptom analysis, intelligent scheduling, and Telugu cultural preservation.

Key Features:
- Intelligent appointment booking with AI symptom analysis
- Smart scheduling to prevent conflicts and optimize slots
- Bilingual support (English and Telugu)
- Interactive health analytics dashboard
- AI chatbot with cultural awareness
- Heritage data collection (places, festivals, proverbs)

Author: Nikhil Akkenapally
License: AGPL-3.0
Version: 1.0.0
"""

import streamlit as st
import pandas as pd
import uuid
import os
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from ai_features import load_ai_components
import plotly.express as px
import plotly.graph_objects as go
import random

# --- CSS for vibrant style ---
st.markdown("""
<style>
.animated-gradient {
  font-size: 2.6rem;
  font-weight: 900;
  background: linear-gradient(-45deg, #ff7e5f, #feb47b, #6dd5ed, #2193b0, #b721ff, #21d4fd);
  background-size: 400% 400%;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  animation: gradientMove 4s ease-in-out infinite;
  text-align: center;
  margin-bottom: 1.2rem;
  letter-spacing: 0.04em;
}
@keyframes gradientMove {
  0% {background-position: 0% 50%;}
  50% {background-position: 100% 50%;}
  100% {background-position: 0% 50%;}
}
.card {
  background: linear-gradient(135deg, #f9d423 0%, #ff4e50 100%);
  border-radius: 18px;
  box-shadow: 0 6px 24px 0 rgba(255,87,34,0.12);
  padding: 1.1rem 1.5rem;
  margin: 1.2rem 0;
  color: #222;
  transition: transform 0.15s, box-shadow 0.15s;
  position: relative;
  border-left: 6px solid #21d4fd;
}
.card:hover {
  transform: scale(1.025) translateY(-2px);
  box-shadow: 0 10px 32px 0 rgba(255,87,34,0.20);
  border-left: 8px solid #b721ff;
}
.stButton > button {
  background: linear-gradient(90deg, #21d4fd 0%, #b721ff 100%);
  color: white;
  font-weight: 700;
  border-radius: 8px;
  border: none;
  transition: background 0.24s, transform 0.14s;
}
.stButton > button:hover {
  background: linear-gradient(90deg, #ff7e5f 0%, #feb47b 100%);
  color: #222;
  transform: scale(1.065) translateY(-3px);
}
</style>
""", unsafe_allow_html=True)

# --- FILE SETUP ---
CSV_FILE = "appointments.csv"

# --- LOAD AI COMPONENTS ---
try:
    ai_components = load_ai_components()
    medical_ai = ai_components['medical_ai']
    telugu_ai = ai_components['telugu_ai']
    chatbot_ai = ai_components['chatbot_ai']
    AI_LOADED = True
except Exception as e:
    st.error(f"Error loading AI components: {e}")
    AI_LOADED = False

# Initialize CSV if it doesn't exist
if not os.path.exists(CSV_FILE):
    df_init = pd.DataFrame(columns=[
        "Appointment ID", "Name", "Age", "Gender", "Phone", "Camp Date", "Time Slot", "Symptoms",
        "Native Place", "Dialect", "Festival", "Proverb/Story", "Created At"])
    df_init.to_csv(CSV_FILE, index=False)

# --- SIDEBAR NAVIGATION ---
st.sidebar.markdown('<h2 style="color:#21d4fd;">🩺 Navigation</h2>', unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "Home"

page = st.sidebar.selectbox(
    "Go to", 
    ["Home", "Book Appointment", "View/Search", "AI Assistant", "Health Analytics"], 
    index=["Home", "Book Appointment", "View/Search", "AI Assistant", "Health Analytics"].index(st.session_state.page)
)
st.session_state.page = page

# --- ANIMATED GRADIENT HEADING ---
st.markdown('<div class="animated-gradient">🌈 MediRepo AI: Smart Healthcare</div>', unsafe_allow_html=True)

# --- HOME PAGE ---
if st.session_state.page == "Home":
    st.markdown("""
    <div style="text-align:center;">
        <h2>Hello! 👋</h2>
        <p style="font-size: 1.2em;">Welcome to <span style="color:#b721ff;font-weight:700;">MediRepo AI</span>!<br>
        Your intelligent Telugu heritage medical camp appointment manager.<br><br>
        <b>🤖 Powered by AI for better healthcare!</b></p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📝 Book Appointment", use_container_width=True):
            st.session_state.page = "Book Appointment"
            st.rerun()
        if st.button("🤖 AI Assistant", use_container_width=True):
            st.session_state.page = "AI Assistant"
            st.rerun()
    with col2:
        if st.button("🔍 View/Search", use_container_width=True):
            st.session_state.page = "View/Search"
            st.rerun()
        if st.button("📊 Health Analytics", use_container_width=True):
            st.session_state.page = "Health Analytics"
            st.rerun()
    
    st.markdown("---")
    st.markdown("### 🌟 AI Health Tip of the Day")
    health_tips = [
        "💧 Stay hydrated! Drink at least 8 glasses of water daily.",
        "🚶‍♂️ Take a 10-minute walk after meals to aid digestion.",
        "😴 Aim for 7-9 hours of quality sleep for optimal health.",
        "🥗 Include colorful fruits and vegetables in your diet.",
        "🧘‍♀️ Practice deep breathing for 5 minutes to reduce stress."
    ]
    tip = random.choice(health_tips)
    st.info(tip)
    st.stop()

# --- BOOKING FORM ---
if st.session_state.page == "Book Appointment":
    st.subheader("📝 Book a Camp Appointment")
    with st.form("appointment_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        name = c1.text_input("Name*", max_chars=40)
        age = c2.number_input("Age*", min_value=0, max_value=120, step=1)
        gender = c1.selectbox("Gender*", ["Male", "Female", "Other"])
        phone = c2.text_input("Phone Number*", max_chars=15)
        camp_date = c1.date_input("Camp Date*", min_value=datetime.now().date())
        time_slot = c2.selectbox("Time Slot*", [
            "09:00 - 10:00 AM", "10:00 - 11:00 AM", "11:00 - 12:00 PM",
            "01:00 - 02:00 PM", "02:00 - 03:00 PM"
        ])
        symptoms = st.text_area("Symptoms*", max_chars=200, help="Describe your symptoms. AI will analyze them!")
        
        # AI Symptom Analysis
        if symptoms and AI_LOADED:
            with st.expander("🤖 AI Symptom Analysis", expanded=True):
                analysis = medical_ai.analyze_symptoms(symptoms)
                risk_colors = {'Low': '🟢', 'Medium': '🟡', 'High': '🟠', 'Critical': '🔴'}
                st.markdown(f"**Risk Level:** {risk_colors[analysis['urgency_level']]} {analysis['urgency_level']}")
                st.markdown(f"**Risk Score:** {analysis['risk_score']}/10")
                if analysis['detected_symptoms']:
                    st.markdown(f"**Detected Symptoms:** {', '.join(analysis['detected_symptoms'])}")
                st.markdown("**AI Recommendations:**")
                for rec in analysis['recommendations']:
                    st.markdown(f"- {rec}")
                if analysis['urgency_level'] in ['High', 'Critical']:
                    st.error("⚠️ High priority case detected!")
        
        with st.expander("✨ Telugu Heritage (Optional)"):
            native_place = st.text_input("Native Place")
            dialect = st.text_input("Dialect")
            festival = st.text_input("Favorite Telugu Festival")
            proverb = st.text_area("Favorite Proverb/Story")

        submitted = st.form_submit_button("Book Appointment 🚀")
        
    if submitted:
        if not name or not phone or not symptoms or not age:
            st.error("Please fill all required fields marked with *.")
        else:
            appt_id = str(uuid.uuid4())[:8].upper()
            created_at = datetime.now().strftime("%Y-%m-%d %H:%M")
            data = {
                "Appointment ID": appt_id, "Name": name, "Age": age, "Gender": gender,
                "Phone": phone, "Camp Date": camp_date.strftime("%Y-%m-%d"),
                "Time Slot": time_slot, "Symptoms": symptoms,
                "Native Place": native_place, "Dialect": dialect,
                "Festival": festival, "Proverb/Story": proverb,
                "Created At": created_at
            }
            df = pd.read_csv(CSV_FILE)
            df = pd.concat([df, pd.DataFrame([data])], ignore_index=True)
            df.to_csv(CSV_FILE, index=False)
            st.success(f"🎉 Appointment booked! ID: {appt_id}")
            st.balloons()

# --- SEARCH / VIEW ---
if st.session_state.page == "View/Search":
    st.subheader("🔍 Search/View Appointments")
    df = pd.read_csv(CSV_FILE)
    search_mode = st.radio("Search by:", ["Appointment ID", "Phone Number"], horizontal=True)
    search_query = st.text_input("Enter " + ("Appointment ID" if search_mode == "Appointment ID" else "Phone Number"))

    if st.button("Search 🔎"):
        if search_query.strip() == "":
            st.warning("Please enter a value to search.")
        else:
            if search_mode == "Appointment ID":
                match = df[df["Appointment ID"].str.upper() == search_query.strip().upper()]
            else:
                match = df[df["Phone"].astype(str).str.strip() == search_query.strip()]
            
            if match.empty:
                st.error("❌ No appointment found.")
            else:
                for _, row in match.iterrows():
                    st.markdown(f"**{row['Name']}** - ID: {row['Appointment ID']}")
                    st.write(f"Date: {row['Camp Date']} | Time: {row['Time Slot']} | Symptoms: {row['Symptoms']}")

    with st.expander("📋 Show All Appointments"):
        if df.empty:
            st.info("No appointments booked yet.")
        else:
            st.dataframe(df[['Appointment ID', 'Name', 'Phone', 'Camp Date', 'Time Slot']])

# --- AI ASSISTANT PAGE ---
if st.session_state.page == "AI Assistant":
    st.subheader("🤖 AI Health Assistant")
    
    if not AI_LOADED:
        st.error("❌ AI components failed to load.")
        st.stop()
    
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    st.markdown("### 💬 Chat with MediRepo AI")
    st.markdown("Ask me about symptoms, health advice, Telugu culture, or appointments!")
    
    for chat in st.session_state.chat_history:
        if chat['type'] == 'user':
            st.markdown(f"**You:** {chat['message']}")
        else:
            st.markdown(f"**AI:** {chat['message']}")
    
    user_input = st.text_input("Type your message...")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Send 📤"):
            if user_input.strip():
                st.session_state.chat_history.append({'type': 'user', 'message': user_input})
                response = chatbot_ai.process_message(user_input)
                st.session_state.chat_history.append({'type': 'ai', 'message': response['response']})
                st.rerun()
    
    with col2:
        if st.button("Clear Chat 🗑️"):
            st.session_state.chat_history = []
            st.rerun()
    
    # Quick actions
    st.markdown("### ⚡ Quick Actions")
    q_cols = st.columns(4)
    quick_buttons = ["💊 Symptom Check", "📅 Book Help", "🌟 Telugu Culture", "🏥 Health Tips"]
    quick_prompts = ["I have symptoms and need help", "help me book an appointment", 
                     "tell me about telugu culture", "give me health tips"]
    
    for i, (btn, prompt) in enumerate(zip(quick_buttons, quick_prompts)):
        with q_cols[i]:
            if st.button(btn):
                response = chatbot_ai.process_message(prompt)
                st.session_state.chat_history.append({'type': 'ai', 'message': response['response']})
                st.rerun()

# --- HEALTH ANALYTICS PAGE ---
if st.session_state.page == "Health Analytics":
    st.subheader("📊 AI-Powered Health Analytics")
    
    if not os.path.exists(CSV_FILE):
        st.info("No appointment data yet. Book appointments to see analytics!")
    else:
        df = pd.read_csv(CSV_FILE)
        if df.empty:
            st.info("No appointments booked yet.")
        elif not AI_LOADED:
            st.warning("⚠️ AI insights not available")
        else:
            insights = medical_ai.generate_health_insights(df)
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Appointments", insights['total_appointments'])
            with col2:
                high_risk = insights['high_risk_appointments']
                st.metric("High Risk Cases", high_risk)
            with col3:
                age_group = insights['age_groups'].index[0] if not insights['age_groups'].empty else "N/A"
                st.metric("Most Common Age", age_group)
            with col4:
                peak_time = insights['peak_times'].index[0] if not insights['peak_times'].empty else "N/A"
                st.metric("Peak Time", peak_time.split()[0] if peak_time != "N/A" else "N/A")
            
            # Charts
            col1, col2 = st.columns(2)
            with col1:
                if not insights['age_groups'].empty:
                    fig_age = px.pie(values=insights['age_groups'].values, names=insights['age_groups'].index, title="Age Groups")
                    st.plotly_chart(fig_age, use_container_width=True)
            with col2:
                if not insights['gender_distribution'].empty:
                    fig_gender = px.bar(x=insights['gender_distribution'].index, y=insights['gender_distribution'].values, title="Gender Distribution")
                    st.plotly_chart(fig_gender, use_container_width=True)
            
            # AI Recommendations
            st.markdown("### 🤖 AI Insights")
            risk_pct = (high_risk / insights['total_appointments']) * 100
            if risk_pct > 20:
                st.error(f"⚠️ High risk: {risk_pct:.1f}% of cases are high-risk")
            elif risk_pct > 10:
                st.warning(f"🟡 Moderate risk: {risk_pct:.1f}%")
            else:
                st.success(f"✅ Low risk: {risk_pct:.1f}%")

st.markdown("---")
st.markdown("<div style='text-align:center; color:#888;'>Made with ❤️ for Telugu Community • MediRepo AI</div>", unsafe_allow_html=True)
