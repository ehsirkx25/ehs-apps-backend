# EcoSafety Pulse - Backend API

FastAPI Backend Engine for **EcoSafety Pulse** (Enterprise EHS & Energy Awareness Platform).

## Features & Endpoints
- `GET /api/v1/health` - Health Check
- `POST /api/v1/carbon/calculate` - Environmental carbon footprint calculator
- `POST /api/v1/ai/assess-hazard` - AI Hazard assessment & energy efficiency analysis

## Setup & Running Locally

1. Create a virtual environment:
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the FastAPI server:
```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Server will start at `http://localhost:8000`.
Swagger documentation is available at `http://localhost:8000/docs`.

## Deployment
Compatible with Render, Koyeb, Railway, Heroku, or any Docker/Python hosting provider.
