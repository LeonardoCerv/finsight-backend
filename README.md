# Finsight Backend

Backend API for HackMIT 2025 project, providing financial insights and analysis.

## Features

- Transaction data retrieval from Nessie API
- Loan and credit score information
- AI-powered financial analysis using Google Gemini
- Mock data support for development

## Deployment to Railway

### Prerequisites

- Railway account
- API keys for Google AI and Nessie

### Environment Variables

Set the following environment variables in Railway dashboard:

- `GOOGLE_AI_API_KEY`: Your Google AI API key
- `NESSIE_API_KEY`: Your Nessie API key
- `USE_MOCK`: Set to `false` for production
- `DEBUG`: Set to `false` for production
- `PORT`: Automatically set by Railway

### Deployment Steps

1. Connect your GitHub repository to Railway
2. Railway will automatically detect the Python app and use the Procfile
3. Set the environment variables in the Railway dashboard
4. Deploy

The app will be available at `https://your-app-name.up.railway.app`

## Local Development

1. Clone the repository
2. Create a virtual environment: `python -m venv .venv`
3. Activate: `source .venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and fill in your API keys
6. Run: `python run.py`

## API Endpoints

- `GET /`: Health check
- `GET /api/transactions`: Get user transactions
- `GET /api/loans`: Get loan information
- `GET /api/credit-score`: Get credit score
- `GET /api/loans-credit-summary`: Get combined loans and credit summary
- `POST /api/generate-analysis`: Generate AI financial analysis