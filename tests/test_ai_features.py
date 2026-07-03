"""
Test suite for MediRepo AI features.

This module contains tests for the AI components including:
- Symptom analysis and risk assessment
- Smart scheduling
- Telugu cultural integration
- Chatbot intent recognition
"""

import pytest
from datetime import datetime, timedelta
import pandas as pd
from ai_features import MedicalAI, TeluguAI, ChatbotAI


class TestMedicalAI:
    """Tests for MedicalAI class."""
    
    def setup_method(self):
        """Initialize MedicalAI instance for each test."""
        self.medical_ai = MedicalAI()
    
    def test_symptom_analysis_low_risk(self):
        """Test symptom analysis for low-risk symptoms."""
        result = self.medical_ai.analyze_symptoms("I have a minor cough")
        assert result['urgency_level'] in ['Low', 'Medium']
        assert result['risk_score'] <= 5
    
    def test_symptom_analysis_high_risk(self):
        """Test symptom analysis for high-risk symptoms."""
        result = self.medical_ai.analyze_symptoms("severe chest pain and difficulty breathing")
        assert result['urgency_level'] in ['High', 'Critical']
        assert result['risk_score'] >= 8
    
    def test_symptom_analysis_has_recommendations(self):
        """Test that symptom analysis provides recommendations."""
        result = self.medical_ai.analyze_symptoms("I have fever")
        assert 'recommendations' in result
        assert len(result['recommendations']) > 0
    
    def test_health_recommendations_emergency(self):
        """Test health recommendations for emergency cases."""
        recommendations = self.medical_ai.get_health_recommendations(['chest pain'], 'Critical')
        assert any('emergency' in rec.lower() or 'hospital' in rec.lower() for rec in recommendations)
    
    def test_smart_scheduling_empty_df(self):
        """Test smart scheduling with empty dataframe."""
        empty_df = pd.DataFrame()
        date = datetime.now().date()
        result = self.medical_ai.smart_scheduling(empty_df, date, "09:00 - 10:00 AM")
        assert result['availability'] == 'Available'
        assert result['recommended_slot'] == "09:00 - 10:00 AM"


class TestTeluguAI:
    """Tests for TeluguAI class."""
    
    def setup_method(self):
        """Initialize TeluguAI instance for each test."""
        self.telugu_ai = TeluguAI()
    
    def test_festival_recognition(self):
        """Test Telugu festival recognition."""
        insights = self.telugu_ai.get_cultural_insight("ugadi")
        assert len(insights) > 0
        assert any('ఉగాది' in insight for insight in insights)
    
    def test_place_recognition(self):
        """Test Telugu place recognition."""
        insights = self.telugu_ai.get_cultural_insight("tirupati")
        assert len(insights) > 0
        assert any('Venkateswara' in insight or 'Temple' in insight for insight in insights)
    
    def test_health_proverb_recognition(self):
        """Test Telugu health proverb generation."""
        insights = self.telugu_ai.get_cultural_insight("health and medicine")
        assert len(insights) > 0
        assert any('సుభాషితం' in insight for insight in insights)
    
    def test_culture_keyword_detection(self):
        """Test culture keyword detection."""
        insights = self.telugu_ai.get_cultural_insight("telugu culture and tradition")
        assert len(insights) > 0
        assert any('Culture' in insight or 'Arts' in insight for insight in insights)


class TestChatbotAI:
    """Tests for ChatbotAI class."""
    
    def setup_method(self):
        """Initialize ChatbotAI instance for each test."""
        self.chatbot_ai = ChatbotAI()
    
    def test_message_intent_greeting(self):
        """Test greeting intent recognition."""
        intent = self.chatbot_ai.analyze_message_intent("hello")
        assert intent in ['greeting', 'general']
    
    def test_message_intent_emergency(self):
        """Test emergency intent recognition."""
        intent = self.chatbot_ai.analyze_message_intent("I am bleeding heavily")
        assert intent == 'emergency'
    
    def test_message_intent_symptoms(self):
        """Test symptoms intent recognition."""
        intent = self.chatbot_ai.analyze_message_intent("I have fever and headache")
        assert intent == 'symptoms'
    
    def test_message_intent_appointment(self):
        """Test appointment intent recognition."""
        intent = self.chatbot_ai.analyze_message_intent("I need to book an appointment")
        assert intent == 'appointment'
    
    def test_process_message_returns_response(self):
        """Test that process_message returns proper response structure."""
        result = self.chatbot_ai.process_message("Hello")
        assert 'response' in result
        assert 'type' in result
        assert isinstance(result['response'], str)
        assert len(result['response']) > 0
    
    def test_process_message_empty_input(self):
        """Test process_message with empty input."""
        result = self.chatbot_ai.process_message("")
        assert 'response' in result
        assert isinstance(result['response'], str)


class TestIntegration:
    """Integration tests for AI components."""
    
    def test_full_appointment_flow(self):
        """Test complete appointment booking flow."""
        medical_ai = MedicalAI()
        telugu_ai = TeluguAI()
        
        # Analyze symptoms
        symptoms_result = medical_ai.analyze_symptoms("తలనొప్పి - headache")
        assert symptoms_result['urgency_level'] is not None
        
        # Check scheduling
        df = pd.DataFrame()
        scheduling_result = medical_ai.smart_scheduling(df, datetime.now().date(), "09:00 - 10:00 AM")
        assert scheduling_result['availability'] is not None
    
    def test_chatbot_cultural_response(self):
        """Test chatbot cultural responses."""
        chatbot_ai = ChatbotAI()
        
        result = chatbot_ai.process_message("tell me about telugu culture")
        assert result['response'] is not None
        assert 'Culture' in result['response'] or 'culture' in result['response'].lower()


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
