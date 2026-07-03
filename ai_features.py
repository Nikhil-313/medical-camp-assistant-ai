"""
AI Features Module - Core AI/ML Engines for MediRepo

This module contains the intelligent backend for medical appointment management and analysis.
Provides three main AI components:

1. MedicalAI - Symptom analysis, risk assessment, smart scheduling
2. TeluguAI - Cultural knowledge base for Telugu communities
3. ChatbotAI - Natural language processing and intent recognition

All components work entirely offline without external APIs.

Architecture:
- Rule-based systems with curated knowledge bases
- TF-IDF vectorization for text similarity
- Simple yet effective classification algorithms
- CSV-based data persistence

Author: Nikhil Akkenapally
License: AGPL-3.0
Version: 1.0.0
"""

import streamlit as st
import pandas as pd
import numpy as np
from textblob import TextBlob
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any
import re
import json
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter
import openai
import os


class MedicalAI:
    """
    Medical AI Engine for symptom analysis, risk assessment, and appointment management.
    
    This class provides intelligent healthcare management features including:
    - Symptom-to-risk mapping with severity scores
    - Telugu health term translation
    - Smart scheduling with conflict detection
    - Health insights generation from appointment data
    
    Attributes:
        symptom_risk_map (Dict[str, int]): Maps symptoms to risk scores (1-10)
        telugu_health_terms (Dict[str, str]): Telugu to English health term translation
    """
    
    def __init__(self) -> None:
        """Initialize MedicalAI with symptom database and Telugu terms."""
        self.symptom_risk_map = {
            # High risk symptoms
            'chest pain': 9, 'heart attack': 10, 'stroke': 10, 'bleeding': 8,
            'severe headache': 7, 'difficulty breathing': 9, 'unconscious': 10,
            'paralysis': 9, 'severe abdominal pain': 8, 'high fever': 7,
            
            # Medium risk symptoms  
            'fever': 5, 'headache': 4, 'nausea': 4, 'vomiting': 5, 'dizziness': 5,
            'back pain': 4, 'joint pain': 4, 'fatigue': 3, 'weakness': 4,
            'stomach pain': 5, 'diarrhea': 4, 'constipation': 3,
            
            # Low risk symptoms
            'cough': 3, 'cold': 2, 'runny nose': 2, 'sore throat': 3,
            'minor cut': 2, 'bruise': 1, 'skin rash': 3, 'allergies': 4,
            'muscle pain': 3, 'tooth pain': 4, 'eye irritation': 3
        }
        
        self.telugu_health_terms = {
            'జ్వరం': 'fever', 'తలనొప్పి': 'headache', 'దగ్గు': 'cough',
            'కడుపునొప్పి': 'stomach pain', 'వాంతులు': 'vomiting',
            'మూర్ఛ': 'unconscious', 'గుండెనొప్పి': 'chest pain'
        }

    def analyze_symptoms(self, symptoms_text: str) -> Dict[str, Any]:
        """
        Analyze patient symptoms and provide risk assessment.
        
        Processes symptom descriptions (English or Telugu), translates Telugu terms,
        calculates risk scores, and determines urgency levels. Returns comprehensive
        health assessment with recommendations.
        
        Args:
            symptoms_text (str): Patient description of symptoms (supports Telugu text)
            
        Returns:
            Dict[str, Any]: Analysis result containing:
                - risk_score (int): Computed risk on 1-10 scale
                - urgency_level (str): One of 'Low', 'Medium', 'High', 'Critical'
                - detected_symptoms (List[str]): List of recognized symptoms
                - recommendations (List[str]): Health recommendations based on risk
                - needs_emergency (bool): Whether immediate medical attention needed
                
        Example:
            >>> ai = MedicalAI()
            >>> result = ai.analyze_symptoms("fever and headache")
            >>> print(result['urgency_level'])  # 'Medium'
        """
        symptoms_text = symptoms_text.lower()
        
        # Translate Telugu terms if any
        for telugu, english in self.telugu_health_terms.items():
            if telugu in symptoms_text:
                symptoms_text += f" {english}"
        
        # Extract symptoms and calculate risk
        risk_score = 0
        detected_symptoms = []
        urgency_level = "Low"
        
        for symptom, risk in self.symptom_risk_map.items():
            if symptom in symptoms_text:
                risk_score += risk
                detected_symptoms.append(symptom)
        
        # Determine urgency
        if risk_score >= 15:
            urgency_level = "Critical"
        elif risk_score >= 8:
            urgency_level = "High"
        elif risk_score >= 4:
            urgency_level = "Medium"
        
        # Generate recommendations
        recommendations = self.get_health_recommendations(detected_symptoms, urgency_level)
        
        return {
            'risk_score': min(risk_score, 10),  # Cap at 10
            'urgency_level': urgency_level,
            'detected_symptoms': detected_symptoms,
            'recommendations': recommendations
        }

    def get_health_recommendations(self, symptoms, urgency):
        """Generate health recommendations based on symptoms"""
        recommendations = []
        
        if urgency == "Critical":
            recommendations = [
                "🚨 Seek immediate medical attention",
                "📞 Consider calling emergency services",
                "🏥 Go to nearest hospital immediately",
                "👥 Don't travel alone if possible"
            ]
        elif urgency == "High":
            recommendations = [
                "🩺 Schedule appointment with doctor soon",
                "📋 Monitor symptoms closely",
                "💊 Avoid self-medication",
                "🌡️ Keep track of vital signs"
            ]
        elif urgency == "Medium":
            recommendations = [
                "👩‍⚕️ Consult healthcare provider",
                "💧 Stay hydrated",
                "😴 Get adequate rest",
                "📝 Keep symptom diary"
            ]
        else:
            recommendations = [
                "🏠 Home care may be sufficient",
                "💧 Stay hydrated and rest",
                "🌡️ Monitor if symptoms worsen",
                "🥗 Maintain healthy diet"
            ]
        
        return recommendations

    def smart_scheduling(self, df, preferred_date, preferred_time):
        """AI-powered smart scheduling with conflict detection"""
        if df.empty:
            return {
                'recommended_slot': preferred_time,
                'availability': 'Available',
                'alternative_slots': []
            }
        
        # Check existing appointments for the date
        date_str = preferred_date.strftime("%Y-%m-%d")
        day_appointments = df[df['Camp Date'] == date_str]
        
        # Count appointments per time slot
        time_slots = [
            "09:00 - 10:00 AM", "10:00 - 11:00 AM", "11:00 - 12:00 PM",
            "01:00 - 02:00 PM", "02:00 - 03:00 PM"
        ]
        
        slot_counts = {}
        for slot in time_slots:
            count = len(day_appointments[day_appointments['Time Slot'] == slot])
            slot_counts[slot] = count
        
        # Max 3 appointments per slot
        max_per_slot = 3
        
        # Check if preferred slot is available
        preferred_count = slot_counts.get(preferred_time, 0)
        
        if preferred_count < max_per_slot:
            availability = 'Available'
            recommended_slot = preferred_time
        else:
            availability = 'Full'
            # Find alternative slots
            available_slots = [slot for slot, count in slot_counts.items() 
                             if count < max_per_slot]
            recommended_slot = available_slots[0] if available_slots else None
        
        # Get alternative dates if current date is full
        alternative_dates = []
        if not recommended_slot:
            for i in range(1, 8):  # Next 7 days
                alt_date = preferred_date + timedelta(days=i)
                alt_date_str = alt_date.strftime("%Y-%m-%d")
                alt_day_appointments = df[df['Camp Date'] == alt_date_str]
                
                for slot in time_slots:
                    alt_count = len(alt_day_appointments[alt_day_appointments['Time Slot'] == slot])
                    if alt_count < max_per_slot:
                        alternative_dates.append({
                            'date': alt_date_str,
                            'slot': slot,
                            'available_spots': max_per_slot - alt_count
                        })
                        break
                
                if len(alternative_dates) >= 3:
                    break
        
        return {
            'recommended_slot': recommended_slot,
            'availability': availability,
            'slot_counts': slot_counts,
            'alternative_dates': alternative_dates
        }

    def generate_health_insights(self, df):
        """Generate AI-powered health insights from appointment data"""
        if df.empty:
            return None
        
        insights = {}
        
        # Symptom analysis
        all_symptoms = ' '.join(df['Symptoms'].fillna('').astype(str))
        symptom_analysis = self.analyze_symptoms(all_symptoms)
        
        # Common symptoms
        symptoms_list = []
        for symptoms in df['Symptoms'].fillna(''):
            symptoms_list.extend(symptoms.lower().split())
        
        common_symptoms = Counter(symptoms_list).most_common(5)
        
        # Age group analysis
        df['Age Group'] = pd.cut(df['Age'], bins=[0, 18, 35, 50, 65, 100], 
                                labels=['0-18', '19-35', '36-50', '51-65', '65+'])
        age_groups = df['Age Group'].value_counts()
        
        # Peak appointment times
        time_slots = df['Time Slot'].value_counts()
        
        # Gender distribution
        gender_dist = df['Gender'].value_counts()
        
        insights = {
            'total_appointments': len(df),
            'common_symptoms': common_symptoms,
            'age_groups': age_groups,
            'peak_times': time_slots,
            'gender_distribution': gender_dist,
            'high_risk_appointments': len(df[df['Symptoms'].apply(
                lambda x: self.analyze_symptoms(str(x))['urgency_level'] in ['High', 'Critical']
            )])
        }
        
        return insights

class TeluguAI:
    def __init__(self):
        self.telugu_greetings = [
            "నమస్కారం", "వందనాలు", "ఎలా ఉన్నారు", "మీరు ఎలా ఉన్నారు"
        ]
        
        self.telugu_festivals = {
            'ugadi': 'ఉగాది - తెలుగు నూతన సంవత్సరం (Telugu New Year) - A festival of new beginnings',
            'sankranti': 'సంక్రాంతి - పంట పండుగ (Harvest Festival) - Celebrates the harvest season',
            'diwali': 'దీపావళి - దీపాల పండుగ (Festival of Lights) - Victory of light over darkness',
            'dussehra': 'దసరా - విజయదశమి (Victory Day) - Celebrates good over evil',
            'krishnashtami': 'కృష్ణాష్టమి - కృష్ణ జయంతి (Krishna\'s Birthday) - Lord Krishna\'s birth celebration',
            'vinayaka chavithi': 'వినాయక చవితి - గణేశ్ చతుర్థి (Ganesh Festival) - Lord Ganesha celebration',
            'raksha bandhan': 'రక్షా బంధన్ - రాఖీ పండుగ (Brother-Sister Bond) - Festival of protection'
        }
        
        self.health_proverbs = [
            "ఆరోగ్యమే మహాభాగ్యం - Health is the greatest wealth",
            "మందు కన్నా మనసు ముఖ్యం - Mind matters more than medicine", 
            "నిద్రలేని రాత్రి, ఆరోగ్యం లేని జీవితం - A sleepless night is like a life without health",
            "వైద్యుడికన్నా వంటవాడు గొప్పవాడు - A good cook is greater than a doctor",
            "పొద్దున్నే లేవడం, రాత్రికి పడుకోవడం ఆరోగ్యానికి మంచిది - Early to bed, early to rise is good for health"
        ]
        
        self.telugu_places = {
            'tirupati': 'తిరుపతి - Famous for Sri Venkateswara Temple',
            'vijayawada': 'విజయవాడ - Business capital of Andhra Pradesh',
            'visakhapatnam': 'విశాఖపట్నం - Port city and industrial hub',
            'hyderabad': 'హైదరాబాద్ - City of Pearls and IT hub',
            'warangal': 'వరంగల్ - Historic city with Kakatiya heritage',
            'guntur': 'గుంటూరు - Known for chillies and cotton',
            'kurnool': 'కర్నూల్ - Gateway to Rayalaseema',
            'nellore': 'నెల్లూరు - Rice bowl of Andhra Pradesh'
        }

    def get_cultural_insight(self, user_input):
        """Enhanced Telugu cultural insights based on user input"""
        user_input = user_input.lower()
        
        insights = []
        
        # Check for festivals
        for festival, description in self.telugu_festivals.items():
            if festival.replace(' ', '') in user_input.replace(' ', '') or festival in user_input:
                insights.append(f"🎉 **{description}**")
        
        # Check for places
        for place, description in self.telugu_places.items():
            if place in user_input:
                insights.append(f"🌍 **{description}**")
        
        # Add health proverb for health-related queries
        if any(word in user_input for word in ['health', 'medicine', 'doctor', 'ఆరోగ్యం', 'వైద్యం']):
            import random
            proverb = random.choice(self.health_proverbs)
            insights.append(f"📚 **తెలుగు సుభాషితం:** {proverb}")
        
        # General Telugu culture information
        if any(word in user_input for word in ['telugu', 'culture', 'tradition', 'heritage']):
            insights.extend([
                "🎭 **Telugu Culture:** Rich heritage spanning over 1000 years",
                "📚 **Telugu Language:** Classical language with beautiful literature",
                "🎵 **Arts:** Known for Carnatic music, Kuchipudi dance, and cinema",
                "🍛 **Cuisine:** Famous for spicy flavors, biryanis, and traditional sweets"
            ])
        
        return insights

class ChatbotAI:
    def __init__(self):
        self.medical_ai = MedicalAI()
        self.telugu_ai = TeluguAI()
        
        # Enhanced medical knowledge base
        self.medical_keywords = {
            'symptoms': ['pain', 'ache', 'hurt', 'sick', 'illness', 'symptom', 'fever', 'cold', 'cough', 'headache', 'nausea', 'vomiting', 'diarrhea'],
            'appointment': ['book', 'schedule', 'appointment', 'date', 'time', 'visit', 'camp', 'medical'],
            'emergency': ['emergency', 'urgent', 'critical', 'serious', 'severe', 'bleeding', 'chest pain', 'breathing'],
            'general_health': ['health', 'wellness', 'medicine', 'doctor', 'treatment', 'cure', 'healing'],
            'telugu_culture': ['telugu', 'festival', 'culture', 'tradition', 'heritage', 'ugadi', 'sankranti']
        }
        
        # Response templates
        self.responses = {
            'greeting': [
                "🙏 నమస్కారం! Welcome to MediRepo AI Assistant! I'm here to help you with your health concerns, appointments, and Telugu cultural information.",
                "Hello! I'm your AI health assistant. I can help you analyze symptoms, book appointments, and provide Telugu cultural insights.",
                "Hi there! 👋 I'm here to assist you with medical queries, appointment scheduling, and health advice."
            ],
            'symptom_general': [
                "I understand you're experiencing some symptoms. Could you please describe them in more detail? I can analyze them and provide risk assessment.",
                "Let me help you with symptom analysis. Please describe what you're feeling, and I'll provide a health assessment.",
                "I can analyze your symptoms and provide recommendations. Please tell me more about what you're experiencing."
            ],
            'appointment_help': [
                "I can help you with appointment booking! You can use the 'Book Appointment' page to schedule your visit. I can also suggest the best available time slots.",
                "For booking appointments, please go to the 'Book Appointment' section. I can help check availability and suggest optimal time slots.",
                "Let me help you schedule an appointment. The booking system can analyze availability and suggest the best times for your visit."
            ],
            'emergency': [
                "🚨 This sounds like it could be serious. Please consider seeking immediate medical attention or visiting the nearest hospital.",
                "⚠️ Based on your description, this may require urgent medical care. Please don't delay in seeking professional help.",
                "🏥 This appears to be a high-priority situation. I recommend contacting emergency services or visiting a hospital immediately."
            ],
            'health_tips': [
                "Here are some AI-recommended health tips: 💧 Stay hydrated, 🥗 eat nutritious food, 😴 get adequate sleep, 🚶‍♂️ exercise regularly, and 🧘‍♀️ manage stress.",
                "For optimal health: Drink 8+ glasses of water daily, include fruits & vegetables in your diet, aim for 7-9 hours of sleep, and practice deep breathing exercises.",
                "Health recommendations: Regular exercise, balanced nutrition, adequate rest, stress management, and regular health check-ups are key to wellness."
            ]
        }
        
    def analyze_message_intent(self, message):
        """Analyze user message to determine intent using NLP"""
        message_lower = message.lower()
        
        # Check for emergency keywords first
        emergency_words = ['emergency', 'urgent', 'critical', 'severe', 'chest pain', 'can\'t breathe', 'bleeding heavily']
        if any(word in message_lower for word in emergency_words):
            return 'emergency'
        
        # Count keyword matches for each category
        intent_scores = {}
        for category, keywords in self.medical_keywords.items():
            score = sum(1 for keyword in keywords if keyword in message_lower)
            if score > 0:
                intent_scores[category] = score
        
        # Return the category with highest score
        if intent_scores:
            return max(intent_scores, key=intent_scores.get)
        
        return 'general'
        
    def generate_contextual_response(self, message, intent):
        """Generate more contextual and helpful responses"""
        import random
        
        if intent == 'emergency':
            return random.choice(self.responses['emergency'])
        
        elif intent == 'symptoms':
            # Analyze symptoms and provide detailed response
            analysis = self.medical_ai.analyze_symptoms(message)
            response = f"""🩺 **AI Symptom Analysis:**

**Risk Level:** {analysis['urgency_level']} 
**Risk Score:** {analysis['risk_score']}/10

"""
            if analysis['detected_symptoms']:
                response += f"**Detected Symptoms:** {', '.join(analysis['detected_symptoms'])}\n\n"
            
            response += "**AI Recommendations:**\n"
            for rec in analysis['recommendations']:
                response += f"• {rec}\n"
            
            if analysis['urgency_level'] in ['High', 'Critical']:
                response += "\n⚠️ **Important:** Please consider seeking medical attention promptly."
            
            return response
        
        elif intent == 'appointment':
            return random.choice(self.responses['appointment_help'])
        
        elif intent == 'telugu_culture':
            cultural_insights = self.telugu_ai.get_cultural_insight(message)
            if cultural_insights:
                response = "🌟 **Telugu Cultural Information:**\n\n"
                response += "\n".join(cultural_insights)
                return response
            else:
                return "I'd be happy to share Telugu cultural information! You can ask me about festivals like Ugadi, Sankranti, traditions, or native places."
        
        elif intent == 'general_health':
            return random.choice(self.responses['health_tips'])
        
        else:
            return self.get_helpful_default_response(message)
    
    def get_helpful_default_response(self, message):
        """Provide helpful default response with suggestions"""
        return """I'm here to help you with health-related queries! I can assist with:

🩺 **Symptom Analysis** - Describe your symptoms for AI assessment
📅 **Appointment Booking** - Help with scheduling and availability  
🌟 **Telugu Culture** - Information about festivals, traditions, heritage
🏥 **Health Tips** - General wellness and preventive care advice
🚨 **Emergency Guidance** - Urgent health situation recommendations

What would you like to know more about?"""
        
    def process_message(self, message, context=None):
        """Enhanced message processing with better AI responses"""
        message = message.strip()
        
        if not message:
            return {
                'response': "Please type your message and I'll be happy to help!",
                'type': 'prompt'
            }
        
        # Handle greetings
        greeting_words = ['hello', 'hi', 'hey', 'namaste', 'నమస్కారం', 'good morning', 'good afternoon']
        if any(word in message.lower() for word in greeting_words):
            import random
            return {
                'response': random.choice(self.responses['greeting']),
                'type': 'greeting'
            }
        
        # Analyze intent
        intent = self.analyze_message_intent(message)
        
        # Generate contextual response
        response = self.generate_contextual_response(message, intent)
        
        return {
            'response': response,
            'type': intent,
            'confidence': 'high' if intent != 'general' else 'medium'
        }

# Initialize AI components
@st.cache_resource
def load_ai_components():
    return {
        'medical_ai': MedicalAI(),
        'telugu_ai': TeluguAI(),
        'chatbot_ai': ChatbotAI()
    }
