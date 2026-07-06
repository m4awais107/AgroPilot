# 🌾 AgroPilot — AI Farming Advisor

[![Python 3.11](https://img.shields.io/badge/Python-3.11-green.svg)](https://www.python.org/)
[![Gemini](https://img.shields.io/badge/Model-Gemini%202.0%20Flash-blue.svg)](https://deepmind.google/technologies/gemini/)
[![Google Cloud Run](https://img.shields.io/badge/Deployment-Cloud%20Run-orange.svg)](https://cloud.google.com/run)

AgroPilot is an autonomous AI agent application that acts as a free, 24/7 smart farming advisor accessible via a simple, mobile-friendly web interface. Farmers describe their crop problems, watering questions, or fertilizer dilemmas in plain language and get actionable, localized guidance instantly.

---

## 📋 Problem Statement
Over 40% of Pakistan's population depends on agriculture for their livelihood. Smallholder farmers in Sindh and Punjab often lack direct access to expert agronomists, real-time weather forecasts, and scientific crop disease knowledge. Wrong agricultural decisions—such as spraying pesticides right before heavy rain, applying incorrect fertilizer ratios, or misdiagnosing a pathogen—cost them entire harvests and severe financial losses. 

---

## 🏗️ Multi-Agent Architecture
AgroPilot utilizes a multi-agent hierarchy orchestrated under a single router agent, using the Google Agent Development Kit (ADK) framework:

```
                  [ Farmer User Interface ]
                             │
                             ▼
                    [ OrchestratorAgent ]
                             │
       ┌─────────────────────┼─────────────────────┐
       ▼                     ▼                     ▼
[ WeatherAgent ]    [ CropAdvisorAgent ]   [ Grounding Search ]
  (get_weather)       (get_crop_advice)    (search_farming_info)
       │                     │                     │
       ▼                     ▼                     ▼
OpenWeather API     Built-in Knowledge      Google Search
```

- **OrchestratorAgent**: Receives the user message, decides which sub-agents or tools to delegate to, merges results, and responds in a clean structured format.
- **WeatherAgent**: Specialized in fetching and interpreting weather data to formulate farming-oriented weather warnings.
- **CropAdvisorAgent**: Specialized in looking up regional cultivation data, diagnosing plant symptoms, and calculating fertilizer/irrigation.

---

## 🎓 Demonstrated Course Concepts

1. **Vibe Coding Workflow (Day 1)**: Developed entirely using natural language prompting as the primary interface via Google Antigravity.
2. **Agent Tools & Interoperability (Day 2)**: Integrates Python functions (API requests, database lookups, search engines) registered as tools with Gemini's function calling layer.
3. **Context Engineering & Memory (Day 3)**: Session-based in-memory memory that manages user turn history and extracts contextual facts (e.g. crop grow-type or city location) to customize responses dynamically.
4. **Quality & Security Guardrails (Day 4)**: Implements maximum character limits, session message rate limits, topic classification heuristics, and a dedicated error-logging system.
5. **Prototype to Production (Day 5)**: Complete containerized configuration (`Dockerfile`, `cloudbuild.yaml`), `/health` check endpoints, and observable execution logging.

---

## 🛠️ Local Setup Instructions

### Prerequisites
- Python 3.11+
- Git

### 1. Clone & Navigate
```bash
git clone https://github.com/your-username/agropilot.git
cd agropilot
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Open `.env` and fill in your API keys:
- `GEMINI_API_KEY`: Get a free key from [Google AI Studio](https://aistudio.google.com/).
- `OPENWEATHER_API_KEY`: Get a free tier key from [OpenWeatherMap](https://openweathermap.org/api).

### 4. Run the Application
Start the FastAPI server:
```bash
uvicorn main:app --reload --port 8080
```
Open [http://localhost:8080](http://localhost:8080) in your web browser to start chatting with AgroPilot!

---

## ☁️ Deploying to Google Cloud Run

Deploy AgroPilot directly using Google Cloud Build:

```bash
# Set your Google Cloud Project ID
gcloud config set project YOUR_PROJECT_ID

# Submit the build to Cloud Build
gcloud builds submit --config cloudbuild.yaml
```

Once complete, Cloud Build will output a live URL where your AgroPilot container is deployed and running on Cloud Run!

---

## 📸 Screenshots
*(Insert screenshots of your beautiful chat UI showing crop disease diagnostics and the live weather widget here)*

---

## 👥 Author
Built by Antigravity for the **Google × Kaggle 5-Day AI Agents Vibe Coding Capstone 2026**.

---

## 📄 License
This project is licensed under the MIT License - see the LICENSE file for details.
