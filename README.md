# 🌿 MediRepo - AI-Powered Medical Camp Assistant & Telugu Heritage Preservation

<div align="center">

[![Python Version](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Streamlit App](https://img.shields.io/badge/Streamlit-1.28%2B-red?logo=streamlit&logoColor=white)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-AGPL--3.0-green)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen)](CONTRIBUTING.md)

*An intelligent healthcare management system combining medical efficiency with Telugu cultural preservation*

</div>

---

## 📖 Project Overview

**MediRepo** is an innovative AI-powered healthcare management system that seamlessly integrates:

1. **Healthcare Efficiency** 🏥
   - Streamlined appointment booking & management
   - Intelligent symptom analysis with risk assessment
   - Smart scheduling with conflict detection
   - Real-time availability tracking

2. **Cultural Preservation** 🌍
   - Bilingual support (English & Telugu)
   - Collects heritage data (native places, festivals, proverbs)
   - Creates digital archive of cultural information
   - Promotes Telugu traditions during healthcare

3. **Advanced AI Analytics** 🤖
   - NLP-based health assessment
   - Predictive scheduling algorithms
   - Interactive chatbot assistant
   - Health insights & demographic analytics

---

## ✨ Features

### 📋 Core Features
- ✅ **Smart Appointment Management** - Book, search, manage appointments
- ✅ **AI Symptom Analysis** - Risk assessment (Low/Medium/High/Critical)
- ✅ **Intelligent Scheduling** - AI-optimized slot recommendations
- ✅ **Patient Registry** - Comprehensive health & heritage data
- ✅ **Bilingual Interface** - English & Telugu support

### 🤖 AI Features
- 🧠 **Symptom Risk Assessment** - Real-time severity scoring
- 💬 **AI Chatbot** - Natural language health assistant
- 🌍 **Cultural Integration** - Festival recognition, proverbs, traditions
- 📊 **Analytics Dashboard** - Demographics, trends, insights
- ⏰ **Smart Scheduling** - Conflict detection & alternatives

### 📊 Analytics & Insights
- Demographics visualization (age, gender, location)
- Peak time analysis for resource planning
- Common symptoms tracking
- Risk assessment metrics
- Cultural heritage insights

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | Streamlit, HTML/CSS, Plotly |
| **Backend** | Python 3.9+ |
| **AI/ML** | Scikit-learn, TextBlob, NLP |
| **Data** | Pandas, CSV Storage |
| **Deployment** | Streamlit Cloud, Docker |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip or conda

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/medirepo.git
cd medirepo

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate
# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

Access at `http://localhost:8501`

### Docker Deployment
```bash
docker build -t medirepo .
docker run -p 8501:8501 medirepo
```

---

## 📖 Usage Guide

### 1. Book Appointment
1. Click **📝 Book Appointment**
2. Enter patient details (name, age, gender, phone)
3. Describe symptoms → AI analyzes risk level
4. Select date & time → AI suggests optimal slot
5. Add Telugu heritage info (optional)
6. Click "Book Appointment"

### 2. Search Appointments
1. Go to **🔍 View/Search**
2. Search by Appointment ID or Phone
3. View complete appointment history

### 3. AI Assistant
1. Visit **🤖 AI Assistant**
2. Ask about symptoms, health tips, or Telugu culture
3. Use quick action buttons for instant responses

### 4. View Analytics
1. Access **📊 Health Analytics**
2. See appointment statistics & trends
3. Get AI-powered recommendations

---

## 🤖 AI Features Explained

### Symptom Analysis
- Analyzes patient descriptions for risk level
- Supports Telugu health terms
- Provides personalized health recommendations
- Flags critical cases for immediate attention

### Smart Scheduling
- Prevents appointment slot conflicts
- Maximizes resource utilization
- Suggests alternative dates if full
- Analyzes 7-day availability

### Cultural Knowledge Base
- 7+ Telugu festivals with descriptions
- 5+ Traditional health proverbs
- 8+ Major Telugu city information
- Automatic recognition from user input

---

## 📁 Project Structure

```
medirepo/
├── app.py                    # Main Streamlit app
├── ai_features.py            # AI/ML engines
├── requirements.txt          # Dependencies
├── setup.py                  # Package setup
├── .env.example              # Config template
├── README.md                 # Documentation
├── CONTRIBUTING.md           # Contribution guide
├── DEPLOYMENT.md             # Deployment guide
├── LICENSE                   # AGPL-3.0
└── appointments.csv          # Data (auto-created)
```

---

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=.

# Run specific test
pytest tests/test_ai_features.py -v
```

---

## 📊 Performance

| Metric | Value |
|--------|-------|
| Startup Time | < 5 seconds |
| Response Time | < 1 second |
| Max Appointments | 10,000+ (CSV) |
| Concurrent Users | Unlimited (Streamlit Cloud) |

---

## 🌐 Deployment Options

- **Streamlit Cloud** - Quickest deployment
- **Docker** - Easy containerization  
- **Linux Server** - Full control
- **Cloud Services** - AWS/Azure/GCP support

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed guides.

---

## 🤝 Contributing

Contributions welcome! See [CONTRIBUTING.md](CONTRIBUTING.md).

```bash
git checkout -b feature/your-feature
git commit -m "Add your feature"
git push origin feature/your-feature
```

---

## 📝 License

Licensed under **GNU Affero General Public License v3.0** - See [LICENSE](LICENSE)

---

## 👨‍💻 Author

**Nikhil Akkenapally**
- Email: akkenapallynikhil313@gmail.com
- GitHub: [@yourusername](https://github.com/yourusername)

---

## 🙏 Acknowledgments

- Streamlit team for excellent framework
- Scikit-learn & TextBlob for NLP
- Telugu community for cultural inspiration

---

## 📞 Support

- 🐛 Report bugs via GitHub Issues
- 💡 Suggest features via Discussions
- 📧 Email: akkenapallynikhil313@gmail.com

---

## 🎯 Roadmap

- [ ] PostgreSQL/SQLite integration
- [ ] FastAPI REST endpoints
- [ ] Mobile app (React Native)
- [ ] Google Gemini AI integration
- [ ] Multi-language support
- [ ] Admin dashboard
- [ ] Cloud backup & sync

---

<div align="center">

**Made with ❤️ for the Telugu Community & Healthcare Professionals**

</div>
