# 🌾 AgriAgent – AI-Powered Farming Intelligence Platform

AgriAgent is an agricultural intelligence platform designed to help smallholder farmers make more informed decisions using weather monitoring, crop-risk assessment, and farm management tools.

## 🚀 Features

- 🌦️ Weather monitoring: temperature, humidity, rainfall, and wind.
- 📊 Interactive weather dashboard and charts.
- 🌱 Crop-risk assessment using weather information.
- 📋 Practical field guidance for farmers.
- 🗂️ Farm registration and farm record management.

## 🛠️ Tech Stack

- **Frontend:** Next.js, React, TypeScript
- **Backend:** Python, FastAPI
- **Database:** SQLite
- **Charts:** Recharts
- **Version Control:** Git and GitHub

## ▶️ Local Setup

1. Install the backend dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
2. Install and start the frontend:
   ```bash
   npm install
   npm run dev
   ```
3. Open `http://localhost:3001`. The FastAPI backend runs at `http://localhost:8000`.

Optional environment variables:

- `CORS_ALLOWED_ORIGINS`: comma-separated browser origins allowed to call the API.
- `NEXT_PUBLIC_API_URL`: frontend API base URL, defaulting to `http://localhost:8000`.

## 🔌 API Examples

- `GET /api/weather?location=Bengaluru`
- `GET /api/weather/history?limit=100`
- `POST /api/farms`
- `GET /api/farms?limit=100`
- `GET /api/analytics`

## 🔄 How It Works

Weather Monitoring → Crop Assessment → Field Verification → Informed Decision

## ⚠️ Project Status

AgriAgent is under active development. The current crop-risk assessment uses illustrative starter rules and is not a scientifically validated prediction. Demonstrations may use sample data.

## 👨‍💻 Developer

**Avishek Jaiswal**

GitHub: [Avishek-jaiswal](https://github.com/Avishek-jaiswal)

## 🤝 Feedback

Suggestions from farmers, agricultural experts, and developers are welcome!

**Built to explore how technology can support smarter farming decisions.**