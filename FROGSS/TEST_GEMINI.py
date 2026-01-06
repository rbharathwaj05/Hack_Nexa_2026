"""
Quick test script for Gemini API integration
"""

import sys
import os

# Fix encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from backend.config import GEMINI_API_KEY
    import google.generativeai as genai
    import warnings
    
    # Suppress deprecation warning for now
    warnings.filterwarnings('ignore', category=FutureWarning)
    
    print("Configuring Gemini API...")
    genai.configure(api_key=GEMINI_API_KEY)
    # Try newer models
    try:
        model = genai.GenerativeModel('models/gemini-2.0-flash')
        print("Using model: gemini-2.0-flash")
    except:
        try:
            model = genai.GenerativeModel('models/gemini-flash-latest')
            print("Using model: gemini-flash-latest")
        except:
            model = genai.GenerativeModel('models/gemini-2.5-flash')
            print("Using model: gemini-2.5-flash")
    
    print("OK - Gemini API configured!")
    print(f"API Key: {GEMINI_API_KEY[:20]}...")
    print()
    
    print("Testing Gemini API...")
    response = model.generate_content("Say 'Hello from Gemini!' in one sentence")
    print(f"Response: {response.text.strip()}")
    print()
    
    print("SUCCESS - All tests passed! Gemini API is working correctly.")
    print()
    print("You can now start the servers:")
    print("  1. Backend:  uvicorn backend.app:app --reload")
    print("  2. Frontend: cd frontend && python -m http.server 8080")
    print()
    print("Or use: START_SERVERS.bat")
    
except ImportError as e:
    print(f"ERROR: {e}")
    print()
    print("Please install required packages:")
    print("  pip install google-generativeai pytz python-dotenv")
except Exception as e:
    print(f"ERROR: {e}")
    print()
    print("Please check your API key in backend/config.py")
    import traceback
    traceback.print_exc()

Quick test script for Gemini API integration
"""

import sys
import os

# Fix encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from backend.config import GEMINI_API_KEY
    import google.generativeai as genai
    import warnings
    
    # Suppress deprecation warning for now
    warnings.filterwarnings('ignore', category=FutureWarning)
    
    print("Configuring Gemini API...")
    genai.configure(api_key=GEMINI_API_KEY)
    # Try newer models
    try:
        model = genai.GenerativeModel('models/gemini-2.0-flash')
        print("Using model: gemini-2.0-flash")
    except:
        try:
            model = genai.GenerativeModel('models/gemini-flash-latest')
            print("Using model: gemini-flash-latest")
        except:
            model = genai.GenerativeModel('models/gemini-2.5-flash')
            print("Using model: gemini-2.5-flash")
    
    print("OK - Gemini API configured!")
    print(f"API Key: {GEMINI_API_KEY[:20]}...")
    print()
    
    print("Testing Gemini API...")
    response = model.generate_content("Say 'Hello from Gemini!' in one sentence")
    print(f"Response: {response.text.strip()}")
    print()
    
    print("SUCCESS - All tests passed! Gemini API is working correctly.")
    print()
    print("You can now start the servers:")
    print("  1. Backend:  uvicorn backend.app:app --reload")
    print("  2. Frontend: cd frontend && python -m http.server 8080")
    print()
    print("Or use: START_SERVERS.bat")
    
except ImportError as e:
    print(f"ERROR: {e}")
    print()
    print("Please install required packages:")
    print("  pip install google-generativeai pytz python-dotenv")
except Exception as e:
    print(f"ERROR: {e}")
    print()
    print("Please check your API key in backend/config.py")
    import traceback
    traceback.print_exc()
