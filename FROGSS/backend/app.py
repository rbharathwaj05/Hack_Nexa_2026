"""
FROGSS Backend - Sales & Voice AI API
Serves sales data analytics and provides voice generation for the chatbot.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import pandas as pd
from datetime import datetime, timedelta
import logging
from gtts import gTTS
import os
import hashlib
import re

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create app
app = FastAPI(title="FROGSS Sales API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load data at startup
sales_df = None
customers_df = None

def load_data():
    global sales_df, customers_df
    logger.info("Loading sales data...")
    try:
        sales_df = pd.read_csv("ecommerce/sales_transactions.csv", parse_dates=['transaction_date'])
        logger.info(f"Loaded {len(sales_df)} transactions")
        
        logger.info("Loading customers data...")
        customers_df = pd.read_csv("ecommerce/customers.csv")
        logger.info(f"Loaded {len(customers_df)} customers")
        logger.info("✅ Startup complete!")
    except Exception as e:
        logger.error(f"Error loading data: {e}")

# Load data immediately
load_data()

@app.get("/")
async def root():
    return {"status": "FROGSS Sales API is running", "endpoints": ["/sales/weekly", "/sales/monthly", "/sales/yearly", "/health", "/voice/generate"]}

@app.get("/health")
async def health():
    return {"status": "healthy", "data_loaded": sales_df is not None}

@app.get("/sales/weekly")
async def get_weekly_sales(weeks_back: int = 4):
    if sales_df is None: return {"error": "Data not loaded"}
    
    end_date = datetime.now()
    start_date = end_date - timedelta(weeks=weeks_back)
    
    mask = (sales_df['transaction_date'] >= start_date) & (sales_df['transaction_date'] <= end_date)
    filtered = sales_df[mask].copy()
    
    filtered['week'] = filtered['transaction_date'].dt.isocalendar().week
    filtered['week_label'] = filtered['transaction_date'].dt.strftime('Week %W')
    
    weekly_agg = filtered.groupby('week_label').agg({
        'transaction_id': 'count',
        'quantity': 'sum',
        'total_amount': 'sum'
    }).reset_index()
    
    return {
        'period': f'Last {weeks_back} weeks',
        'total_revenue': float(filtered['total_amount'].sum()),
        'total_orders': int(len(filtered)),
        'total_quantity': int(filtered['quantity'].sum()),
        'avg_order_value': float(filtered['total_amount'].mean()) if len(filtered) > 0 else 0,
        'data': weekly_agg.to_dict('records')
    }

@app.get("/sales/monthly")
async def get_monthly_sales(months_back: int = 12):
    if sales_df is None: return {"error": "Data not loaded"}
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=months_back * 30)
    
    mask = (sales_df['transaction_date'] >= start_date) & (sales_df['transaction_date'] <= end_date)
    filtered = sales_df[mask].copy()
    
    filtered['month'] = filtered['transaction_date'].dt.strftime('%Y-%m')
    
    monthly_agg = filtered.groupby('month').agg({
        'transaction_id': 'count',
        'quantity': 'sum',
        'total_amount': 'sum'
    }).reset_index()
    
    return {
        'period': f'Last {months_back} months',
        'total_revenue': float(filtered['total_amount'].sum()),
        'total_orders': int(len(filtered)),
        'total_quantity': int(filtered['quantity'].sum()),
        'avg_order_value': float(filtered['total_amount'].mean()) if len(filtered) > 0 else 0,
        'data': monthly_agg.to_dict('records')
    }

@app.get("/sales/yearly")
async def get_yearly_sales(years_back: int = 3):
    if sales_df is None: return {"error": "Data not loaded"}
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=years_back * 365)
    
    mask = (sales_df['transaction_date'] >= start_date) & (sales_df['transaction_date'] <= end_date)
    filtered = sales_df[mask].copy()
    
    filtered['year'] = filtered['transaction_date'].dt.year
    
    yearly_agg = filtered.groupby('year').agg({
        'transaction_id': 'count',
        'quantity': 'sum',
        'total_amount': 'sum'
    }).reset_index()
    
    return {
        'period': f'Last {years_back} years',
        'total_revenue': float(filtered['total_amount'].sum()),
        'total_orders': int(len(filtered)),
        'total_quantity': int(filtered['quantity'].sum()),
        'avg_order_value': float(filtered['total_amount'].mean()) if len(filtered) > 0 else 0,
        'data': yearly_agg.to_dict('records')
    }

@app.get("/customer-service/greeting")
async def get_greeting(customer_name: str, gender: str):
    hour = datetime.now().hour
    if 5 <= hour < 12:
        time_greeting = "Good Morning"
    elif 12 <= hour < 17:
        time_greeting = "Good Afternoon"
    elif 17 <= hour < 21:
        time_greeting = "Good Evening"
    else:
        time_greeting = "Good Night"
    
    title = "Sir" if gender.lower() == "male" else "Madam"
    return {"greeting": f"{time_greeting}, {title}!"}

# Voice cache directory
os.makedirs("audio_cache", exist_ok=True)

def clean_text_for_speech(text: str) -> str:
    """Remove markdown formatting and emojis for natural speech"""
    
    # Remove emojis
    emoji_pattern = re.compile("["
        u"\U0001F600-\U0001F64F"  # emoticons
        u"\U0001F300-\U0001F5FF"  # symbols & pictographs
        u"\U0001F680-\U0001F6FF"  # transport & map symbols
        u"\U0001F1E0-\U0001F1FF"  # flags (iOS)
        u"\U00002702-\U000027B0"
        u"\U000024C2-\U0001F251"
        "]+", flags=re.UNICODE)
    text = emoji_pattern.sub('', text)
    
    # Remove markdown bold (**text** or __text__)
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    text = re.sub(r'__(.+?)__', r'\1', text)
    
    # Remove markdown italic (*text* or _text_)
    text = re.sub(r'\*(.+?)\*', r'\1', text)
    text = re.sub(r'_(.+?)_', r'\1', text)
    
    # Remove list markers (- or *)
    text = re.sub(r'^\s*[-*]\s+', '', text, flags=re.MULTILINE)
    
    # Remove markdown headers (# ## ###)
    text = re.sub(r'^#+\s+', '', text, flags=re.MULTILINE)
    
    # Clean up multiple spaces
    text = re.sub(r'\s+', ' ', text)
    
    # Clean up multiple newlines
    text = re.sub(r'\n+', '\n', text)
    
    return text.strip()

@app.post("/voice/generate")
async def generate_voice(request: dict):
    """Generate voice from text using gTTS"""
    text = request.get("text", "")
    if not text:
        return {"error": "No text provided"}
    
    # Clean text for natural speech
    clean_text = clean_text_for_speech(text)
    
    # Create hash for caching (use cleaned text)
    text_hash = hashlib.md5(clean_text.encode()).hexdigest()
    audio_file = f"audio_cache/{text_hash}.mp3"
    
    # Generate if not cached
    if not os.path.exists(audio_file):
        try:
            tts = gTTS(text=clean_text, lang='en', tld='co.in', slow=False)
            tts.save(audio_file)
            logger.info(f"Generated voice for: {clean_text[:50]}...")
        except Exception as e:
            logger.error(f"Voice generation error: {e}")
            return {"error": str(e)}
    
    return FileResponse(audio_file, media_type="audio/mpeg")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
