# Deployment Guide for MediRepo

This guide explains how to deploy MediRepo to different environments.

## Local Development

### Prerequisites
- Python 3.9 or higher
- pip or conda

### Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/medirepo.git
cd medirepo

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Install development dependencies
pip install -e ".[dev]"

# Run the application
streamlit run app.py
```

The application will be available at `http://localhost:8501`

## Production Deployment

### Option 1: Streamlit Cloud (Recommended for Quick Deployment)

1. Push your code to GitHub
2. Go to [Streamlit Cloud](https://streamlit.io/cloud)
3. Click "New app"
4. Select your repository and main file (app.py)
5. Click "Deploy"

Your app will be live at `https://<your-username>-medirepo.streamlit.app`

### Option 2: Deploy on Linux Server

```bash
# SSH into your server
ssh user@your-server.com

# Clone repository
git clone https://github.com/yourusername/medirepo.git
cd medirepo

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run with Streamlit
streamlit run app.py --server.port 80 --server.address 0.0.0.0
```

### Option 3: Docker Deployment

1. Create a Dockerfile:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py"]
```

2. Build and run:
```bash
docker build -t medirepo .
docker run -p 8501:8501 medirepo
```

## Environment Variables

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

Edit `.env` with your configuration.

## Data Persistence

The app stores appointment data in `appointments.csv`. To ensure data persistence:

- In production, consider moving to a database (SQLite, PostgreSQL)
- Backup `appointments.csv` regularly
- Use environment variables for sensitive data

## Performance Tips

1. Use caching: `@st.cache_resource` for AI models
2. Optimize data loading for large CSV files
3. Consider database migration for scalability
4. Monitor server resources

## Troubleshooting

**Issue: App won't start**
- Check Python version: `python --version`
- Verify dependencies: `pip install -r requirements.txt`
- Check port availability: `8501`

**Issue: AI features slow**
- This is normal on first run (model loading)
- Use caching to speed up subsequent runs
- Consider reducing dataset size for testing

**Issue: Data not persisting**
- Ensure `appointments.csv` is writable
- Check file permissions
- Use absolute paths for data storage

## Support

For deployment issues, open an issue on GitHub with:
- Deployment method
- Error messages
- OS and Python version
