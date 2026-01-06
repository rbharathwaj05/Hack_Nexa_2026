"""
Customer Service API Routes
Endpoints for AI-powered customer service
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/customer-service", tags=["customer-service"])

# Global service instances (initialized in app.py)
gemini_service = None
voice_service = None

def init_customer_service(gemini_svc, voice_svc=None):
    """Initialize customer service"""
    global gemini_service, voice_service
    gemini_service = gemini_svc
    voice_service = voice_svc
    if voice_svc:
        logger.info("Customer service routes initialized with voice support")
    else:
        logger.info("Customer service routes initialized without voice support")

class DelayExplanationRequest(BaseModel):
    order_id: str
    customer_name: str
    customer_gender: str
    delay_reason: str
    expected_delivery: str

@router.post("/explain-delay")
async def explain_delay(request: DelayExplanationRequest):
    """Generate AI explanation for delivery delay"""
    try:
        if gemini_service is None:
            raise HTTPException(status_code=500, detail="Gemini service not initialized")
        
        result = gemini_service.explain_delay(
            order_id=request.order_id,
            customer_name=request.customer_name,
            gender=request.customer_gender,
            delay_reason=request.delay_reason,
            expected_delivery=request.expected_delivery
        )
        
        return result
        
    except Exception as e:
        logger.error(f"Delay explanation error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/greeting")
async def get_greeting(customer_name: str, gender: str):
    """Get personalized time and gender-aware greeting"""
    try:
        if gemini_service is None:
            raise HTTPException(status_code=500, detail="Gemini service not initialized")
        
        greeting = gemini_service.generate_greeting(customer_name, gender)
        
        return {
            "greeting": greeting,
            "customer_name": customer_name,
            "gender": gender,
            "time_greeting": gemini_service.get_time_greeting(),
            "salutation": gemini_service.get_gender_salutation(gender)
        }
    except Exception as e:
        logger.error(f"Greeting error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/time-greeting")
async def get_time_greeting():
    """Get current time-based greeting"""
    try:
        if gemini_service is None:
            raise HTTPException(status_code=500, detail="Gemini service not initialized")
        
        from datetime import datetime
        
        return {
            "greeting": gemini_service.get_time_greeting(),
            "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "hour": datetime.now().hour
        }
    except Exception as e:
        logger.error(f"Time greeting error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/voice-response")
async def generate_voice_response(request: DelayExplanationRequest):
    """Generate voice response for delivery delay"""
    try:
        if gemini_service is None:
            raise HTTPException(status_code=500, detail="Gemini service not initialized")
        
        if voice_service is None:
            raise HTTPException(status_code=503, detail="Voice service not available")
        
        # Get text explanation from Gemini
        result = gemini_service.explain_delay(
            order_id=request.order_id,
            customer_name=request.customer_name,
            gender=request.customer_gender,
            delay_reason=request.delay_reason,
            expected_delivery=request.expected_delivery
        )
        
        if not result['success']:
            text_response = result.get('fallback_response', 'Unable to generate response')
        else:
            text_response = result['full_response']
        
        # Convert to speech
        audio_path = voice_service.text_to_speech(
            text=text_response,
            lang='en',
            slow=False,
            tld='co.in'  # Indian English accent
        )
        
        # Return audio file
        return FileResponse(
            audio_path,
            media_type="audio/mpeg",
            filename="response.mp3"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Voice response error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/voice-greeting")
async def get_voice_greeting(customer_name: str, gender: str):
    """Get personalized greeting as audio file"""
    try:
        if gemini_service is None:
            raise HTTPException(status_code=500, detail="Gemini service not initialized")
        
        if voice_service is None:
            raise HTTPException(status_code=503, detail="Voice service not available")
        
        # Generate greeting text
        greeting = gemini_service.generate_greeting(customer_name, gender)
        
        # Convert to speech
        audio_path = voice_service.text_to_speech(
            text=greeting,
            lang='en',
            slow=False,
            tld='co.in'
        )
        
        # Return audio file
        return FileResponse(
            audio_path,
            media_type="audio/mpeg",
            filename="greeting.mp3"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Voice greeting error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
