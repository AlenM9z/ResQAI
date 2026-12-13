# 🚨 ResQAI — From Scattered Information to Coordinated Action

**An AI-powered emergency response and resource coordination platform.**

ResQAI aims to make emergency information easier to understand, organize, and act upon. It uses AI to analyze unstructured emergency reports, identify their urgency, and generate actionable recommendations.

In emergencies, important information can be scattered across text messages, images, voice recordings, and other communication channels. ResQAI explores how AI can help transform this scattered information into structured emergency reports.

---

## 🎯 The Problem

During emergencies, getting the right information to the right people at the right time can be difficult.

Some common challenges include:

- Emergency reports arriving in unstructured formats.
- Difficulty identifying which incidents require immediate attention.
- Delays in understanding the severity of a situation.
- Lack of organized information for response coordination.
- Difficulty converting incoming reports into actionable steps.

## 💡 Our Solution

ResQAI provides an AI-assisted platform that processes emergency information and converts it into structured reports.

Users can submit emergency descriptions and supporting files. The system uses Google's Gemini API to analyze the information and generate a structured assessment, including incident classification, urgency, a summary, and recommended actions.

## ✨ Key Features

### 1. Smart Input
Submit emergency descriptions and supporting files through a centralized interface.

### 2. AI-Powered Analysis
Uses Google's Gemini API to interpret submitted information and identify the type and urgency of an emergency.

### 3. Action Planner
Generates practical recommendations and response steps based on the submitted incident.

### 4. Emergency Dashboard
Displays incident information, urgency levels, and recent reports in a centralized dashboard.

### 5. Resource Directory
Provides a place to discover relevant emergency support and resource information.

### 6. Smart Reporting
Organizes analyzed incidents into structured reports that can be copied or downloaded.

### 7. Multilingual Support
Designed to support English and Hindi emergency analysis.

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| AI Integration | Google Gemini API |
| Database | SQLite |
| Server | Uvicorn |
| File Handling | Python Multipart |

---

## 🏗️ Project Structure

```text
ResQAI/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── ai_engine.py
│   └── database.py
│
├── uploads/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or newer
- Git
- A Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ResQAI.git
```

```bash
cd ResQAI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Linux/macOS:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API

Create your environment file:

```bash
cp .env.example .env
```

Open `.env` and add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=your_supported_gemini_model
```

Obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the application

From the project root:

```bash
uvicorn backend.main:app --reload
```

Open your browser and visit:

```text
http://127.0.0.1:8000
```

---

## 🌐 Deployment

ResQAI can be deployed using a Python-compatible hosting platform such as Render.

Recommended configuration:

| Setting | Value |
|---|---|
| Runtime | Python |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn backend.main:app --host 0.0.0.0 --port $PORT` |

Configure `GEMINI_API_KEY` and `GEMINI_MODEL` through the hosting platform's environment-variable settings.

---

## 🔮 Future Scope

ResQAI is a prototype with room for further development.

Potential improvements include:

- Interactive emergency maps using Leaflet and OpenStreetMap.
- Real-time incident tracking and location visualization.
- Verified emergency service and NGO integrations.
- Improved audio and image understanding.
- More regional language support.
- Real-time coordination between responders.
- Persistent cloud database and authentication.
- Automated notifications for critical incidents.

---

## ⚠️ Important Disclaimer

ResQAI is an experimental prototype intended to demonstrate AI-assisted emergency information processing.

It is not a replacement for emergency services, trained responders, medical professionals, or official disaster-management systems.

AI-generated classifications and recommendations may be inaccurate. Always verify critical information and contact the appropriate emergency services directly.

---

## 👥 Project Information

**Project:** ResQAI  
**Category:** Artificial Intelligence / Emergency Response  
**Purpose:** AI-assisted emergency information analysis and response coordination.

**Tagline:** From scattered information to coordinated action.

---

*Built as a hackathon
