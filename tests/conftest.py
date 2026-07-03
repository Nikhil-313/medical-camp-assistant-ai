"""
Conftest file for pytest configuration.
"""

import pytest
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))


@pytest.fixture
def sample_symptoms():
    """Fixture providing sample symptom inputs."""
    return {
        'low_risk': 'I have a minor cough and runny nose',
        'medium_risk': 'I have fever and headache',
        'high_risk': 'severe headache and high fever',
        'critical': 'chest pain and difficulty breathing'
    }


@pytest.fixture
def sample_appointments_df():
    """Fixture providing sample appointment data."""
    import pandas as pd
    return pd.DataFrame({
        'Appointment ID': ['A1', 'A2', 'A3'],
        'Name': ['John', 'Jane', 'Bob'],
        'Age': [30, 25, 35],
        'Gender': ['Male', 'Female', 'Male'],
        'Phone': ['9999999999', '8888888888', '7777777777'],
        'Camp Date': ['2026-07-04', '2026-07-04', '2026-07-05'],
        'Time Slot': ['09:00 - 10:00 AM', '10:00 - 11:00 AM', '09:00 - 10:00 AM'],
        'Symptoms': ['cough', 'fever', 'headache'],
        'Native Place': ['Hyderabad', 'Tirupati', 'Vijayawada'],
        'Dialect': ['Telangana', 'Rayalaseema', 'Coastal'],
        'Festival': ['Ugadi', 'Diwali', 'Sankranti'],
        'Proverb/Story': ['proverb1', 'proverb2', 'proverb3'],
        'Created At': ['2026-07-03 10:00', '2026-07-03 10:30', '2026-07-03 11:00']
    })
