# Hack_Nexa_2026
# FROGSS - Voice-Enabled AI E-Commerce Assistant

**FROGSS** (Fashion Retail Online & Global Smart System) is an intelligent e-commerce platform featuring an autonomous AI chatbot with real-time voice responses. It integrates a powerful Python backend for sales analytics with a modern Next.js frontend to provide a seamless shopping and dashboard experience.

![Voice AI Chatbot](https://media.istockphoto.com/id/1452604857/vector/chatbot-icon-concept.jpg?s=612x612&w=0&k=20&c=M6Yt1sQyQGgHhZJ1_yvQzQeXqRkP5H8aKzJ_xYnZqW4=)

## 🚀 Key Features

*   **🎤 Voice-First AI Experience**: Every chatbot response is spoken aloud automatically using natural-sounding Indian English text-to-speech.
*   **📊 Smart Sales Analytics**: Real-time sales reports (weekly, monthly, yearly) generated from 10,000+ transaction records.
*   **🛒 E-Commerce Dashboard**: Modern, responsive UI tracking revenue, orders, and top products.
*   **🧠 Context-Aware AI**: The autonomous agent understands time (Greetings like "Good Morning"), user gender, and conversation context.
*   **⚡ High Performance**: Optimized backed with lazy-loading and audio caching for instant responses.

## 🛠️ Tech Stack

*   **Frontend**: Next.js 15, Tailwind CSS, Radix UI, TypeScript
*   **Backend**: Python (FastAPI), Pandas (Data Analysis), gTTS (Google Text-to-Speech)
*   **AI**: Google Gemini (via Genkit)
*   **Data**: CSV-based dataset (Sales, Products, Customers)

## ⚙️ Setup Instructions

### Prerequisites
*   Node.js (v18+)
*   Python (v3.9+)
*   Google AI API Key (for the chatbot foundation model)

### 1. Backend Setup (FROGSS)

Navigate to the backend directory:
```bash
cd FROGSS
```

Install dependencies:
```bash
pip install fastapi uvicorn pandas gtts requests
```

Run the server:
```bash
# This runs the optimized Voice AI backend
python backend/app.py
```
*Server runs on: `http://localhost:8000`*

### 2. Frontend Setup (Studio-Main)

Navigate to the frontend directory:
```bash
cd studio-main/studio-main
```

Install dependencies:
```bash
npm install
```

Start the development server:
```bash
npm run dev
```
*Frontend runs on: `http://localhost:3000`*

## 🎯 How to Use

1.  Open **`http://localhost:3000`** in your browser.
2.  Navigate to the **Dashboard** and click on the **Chatbot Icon**.
3.  **Ask the AI**:
    *   *"Give me the weekly sales report"*
    *   *"Who is your best customer?"*
    *   *"What is the total revenue?"*
4.  **Listen**: The AI will speak the answer to you automatically!

## 📂 Project Structure

```
FROGSS/
├── backend/
│   ├── app.py              # Main FastAPI server with Voice & Sales API
│   ├── services/           # Analytics logic
│   └── audio_cache/        # Cached voice files (auto-generated)
├── ecommerce/              # Data files (CSV)
└── frontend/               # Legacy HTML dashboard (optional)

studio-main/
├── studio-main/
│   ├── src/
│   │   ├── app/dashboard/chatbot/  # AI Chatbot UI with Voice Player
│   │   ├── ai/flows/               # Autonomous agent logic
│   │   └── lib/api.ts              # API integration layer
└── ...
```

## 👨‍💻 Created By
Bharath & Team

---
*Submitted for Hack_Nexa_2026*
