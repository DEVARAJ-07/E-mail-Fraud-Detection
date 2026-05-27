"""
FastAPI Backend for Cyber Sentinel AI
Email Fraud Detection API
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from datetime import datetime
from model import FraudDetectionModel
from features import detect_psychological_triggers
from risk_engine import calculate_risk_score
import re


# Initialize FastAPI app
app = FastAPI(
    title="Cyber Sentinel AI",
    description="AI-powered Email Fraud Detection API",
    version="1.0.0"
)

# Enable CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize ML model
fraud_detector = FraudDetectionModel()

# In-memory storage for analysis history
analysis_history = []


# Request/Response models
class EmailRequest(BaseModel):
    """Email analysis request schema"""
    subject: str
    body: str
    sender_email: str = ""


class EmailResponse(BaseModel):
    """Email analysis response schema"""
    risk_score: float
    threat_level: str
    threat_type: str
    ml_probability: float
    psychological_triggers: list
    recommended_action: str
    urls_found: list = []
    domain_risk: dict = {}
    sender_domain: str = ""
    sender_risk_score: float = 0.0
    sender_flags: list = []
    risk_explanation: str = ""
    analysis_id: str = None
    timestamp: str = None


@app.on_event("startup")
async def startup_event():
    """Load ML model on application startup"""
    try:
        fraud_detector.load_model()
        print("✅ Cyber Sentinel AI is ready!")
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        print("⚠️  Please run 'python train_model.py' first to train the model.")


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "service": "Cyber Sentinel AI",
        "message": "Email Fraud Detection API is running"
    }


@app.post("/analyze-email", response_model=EmailResponse)
async def analyze_email(request: EmailRequest):
    """
    Analyze email for fraud indicators
    
    - URL extraction and domain analysis
    """
    try:
        # Combine subject and body for analysis
        full_text = f"{request.subject} {request.body}"
        
        # Step 1: ML Model Prediction
        ml_probability = fraud_detector.predict(full_text)
        
        # Step 2: Psychological Trigger Detection
        trigger_analysis = detect_psychological_triggers(full_text)
        
        # Step 3: Risk Scoring Engine with contextual boosting
        risk_assessment = calculate_risk_score(
            ml_probability=ml_probability,
            trigger_score=trigger_analysis["trigger_score"],
            trigger_flags={
                "has_urgency": trigger_analysis["has_urgency"],
                "has_authority": trigger_analysis["has_authority"],
                "has_financial": trigger_analysis["has_financial"],
                "has_confidential": trigger_analysis["has_confidential"]
            }
        )
        
        # Step 4: URL Extraction and Domain Risk Analysis
        urls_found = extract_urls(request.body)
        domain_risk = analyze_domain_risk(urls_found)
        
        # Step 5: Sender Intelligence Analysis
        sender_analysis = analyze_sender_email(
            request.sender_email,
            request.subject,
            trigger_analysis
        )
        
        # Step 6: Generate Risk Explanation
        risk_explanation = generate_risk_explanation(
            data={
                "risk_score": risk_assessment["risk_score"],
                "threat_level": risk_assessment["threat_level"],
                "threat_type": risk_assessment["threat_type"],
                "ml_probability": ml_probability,
                "triggers": trigger_analysis,
                "domain_risk": domain_risk,
                "sender_analysis": sender_analysis
            }
        )
        
        # Generate analysis ID and timestamp
        analysis_id = f"AN-{len(analysis_history) + 1:06d}"
        timestamp = datetime.now().isoformat()
        
        # Combine results
        response = EmailResponse(
            risk_score=risk_assessment["risk_score"],
            threat_level=risk_assessment["threat_level"],
            threat_type=risk_assessment["threat_type"],
            ml_probability=round(ml_probability, 4),
            psychological_triggers=trigger_analysis["triggers"],
            recommended_action=risk_assessment["recommended_action"],
            urls_found=urls_found,
            domain_risk=domain_risk,
            sender_domain=sender_analysis["sender_domain"],
            sender_risk_score=sender_analysis["sender_risk_score"],
            sender_flags=sender_analysis["sender_flags"],
            risk_explanation=risk_explanation,
            analysis_id=analysis_id,
            timestamp=timestamp
        )
        
        # Store in history
        history_entry = {
            "analysis_id": analysis_id,
            "timestamp": timestamp,
            "subject": request.subject,
            "risk_score": risk_assessment["risk_score"],
            "threat_level": risk_assessment["threat_level"],
            "threat_type": risk_assessment["threat_type"],
            "ml_probability": round(ml_probability, 4),
            "triggers": trigger_analysis["triggers"],
            "trigger_count": len([t for t in trigger_analysis["triggers"] if t != "None detected"])
        }
        analysis_history.append(history_entry)
        
        return response
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )


@app.get("/health")
async def health_check():
    """Detailed health check with model status"""
    model_loaded = fraud_detector.model is not None
    return {
        "status": "healthy" if model_loaded else "degraded",
        "model_loaded": model_loaded,
        "api_version": "1.0.0"
    }


@app.get("/history")
async def get_history():
    """Get analysis history"""
    return {
        "total_analyses": len(analysis_history),
        "history": analysis_history[-50:]  # Return last 50 entries
    }


@app.get("/stats")
async def get_stats():
    """Get aggregated statistics"""
    if not analysis_history:
        return {
            "total_analyzed": 0,
            "high_threat_count": 0,
            "medium_threat_count": 0,
            "low_threat_count": 0,
            "average_risk_score": 0,
            "threat_types": {}
        }
    
    high_count = sum(1 for entry in analysis_history if entry["threat_level"] == "High")
    medium_count = sum(1 for entry in analysis_history if entry["threat_level"] == "Medium")
    low_count = sum(1 for entry in analysis_history if entry["threat_level"] == "Low")
    
    avg_risk = sum(entry["risk_score"] for entry in analysis_history) / len(analysis_history)
    
    # Count threat types
    threat_types = {}
    for entry in analysis_history:
        threat_type = entry.get("threat_type", "Unknown")
        threat_types[threat_type] = threat_types.get(threat_type, 0) + 1
    
    return {
        "total_analyzed": len(analysis_history),
        "high_threat_count": high_count,
        "medium_threat_count": medium_count,
        "low_threat_count": low_count,
        "average_risk_score": round(avg_risk, 2),
        "threat_types": threat_types
    }


def extract_urls(text: str) -> list:
    """Extract URLs from email text"""
    url_pattern = r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+'
    urls = re.findall(url_pattern, text)
    return urls


def analyze_domain_risk(urls: list) -> dict:
    """
    Prototype domain risk analysis
    Flags suspicious patterns in URLs
    """
    if not urls:
        return {"status": "safe", "message": "No URLs detected in email"}
    
    risk_indicators = []
    suspicious_patterns = {
        "numbers_in_domain": False,
        "excessive_hyphens": False,
        "suspicious_tld": False,
        "ip_address": False
    }
    
    for url in urls:
        # Extract domain
        domain_match = re.search(r'://([^/]+)', url)
        if domain_match:
            domain = domain_match.group(1)
            
            # Check for numbers in domain
            if re.search(r'\d{2,}', domain):
                suspicious_patterns["numbers_in_domain"] = True
                risk_indicators.append(f"Domain contains multiple numbers: {domain}")
            
            # Check for excessive hyphens
            if domain.count('-') >= 3:
                suspicious_patterns["excessive_hyphens"] = True
                risk_indicators.append(f"Domain has excessive hyphens: {domain}")
            
            # Check for suspicious TLDs
            suspicious_tlds = ['.tk', '.ml', '.ga', '.cf', '.gq', '.xyz', '.top']
            if any(domain.endswith(tld) for tld in suspicious_tlds):
                suspicious_patterns["suspicious_tld"] = True
                risk_indicators.append(f"Suspicious TLD detected: {domain}")
            
            # Check for IP address
            if re.match(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', domain):
                suspicious_patterns["ip_address"] = True
                risk_indicators.append(f"Direct IP address used: {domain}")
    
    risk_level = "high" if len(risk_indicators) >= 2 else "medium" if risk_indicators else "low"
    
    return {
        "status": "suspicious" if risk_indicators else "safe",
        "risk_level": risk_level,
        "domains": urls,
        "indicators": risk_indicators if risk_indicators else ["No suspicious patterns detected"],
        "patterns": suspicious_patterns,
        "note": "Prototype Risk Indicator - Basic pattern matching"
    }


def analyze_sender_email(sender_email: str, subject: str, trigger_analysis: dict) -> dict:
    """
    Analyze sender email for identity risk and impersonation indicators
    
    Args:
        sender_email: Sender's email address
        subject: Email subject (for context)
        trigger_analysis: Psychological trigger analysis results
        
    Returns:
        dict with sender_domain, sender_risk_score, and sender_flags
    """
    if not sender_email or sender_email == "":
        return {
            "sender_domain": "Not provided",
            "sender_risk_score": 0.0,
            "sender_flags": ["No sender email provided"]
        }
    
    sender_flags = []
    risk_score = 0.0
    
    # Extract domain from email
    if '@' in sender_email:
        sender_domain = sender_email.split('@')[1].lower()
        sender_name = sender_email.split('@')[0].lower()
    else:
        return {
            "sender_domain": "Invalid",
            "sender_risk_score": 0.5,
            "sender_flags": ["Invalid email format"]
        }
    
    # Check 1: Suspicious TLD
    suspicious_tlds = ['.tk', '.ml', '.ga', '.cf', '.gq', '.xyz', '.top', '.club', '.online']
    if any(sender_domain.endswith(tld) for tld in suspicious_tlds):
        sender_flags.append(f"Suspicious TLD detected: {sender_domain}")
        risk_score += 0.3
    
    # Check 2: Free email providers (unusual for business communications)
    free_providers = ['gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com', 'aol.com', 'protonmail.com']
    if sender_domain in free_providers:
        sender_flags.append(f"Free email provider: {sender_domain}")
        risk_score += 0.15
    
    # Check 3: Domain contains excessive hyphens
    if sender_domain.count('-') >= 3:
        sender_flags.append(f"Excessive hyphens in domain: {sender_domain}")
        risk_score += 0.2
    
    # Check 4: Domain contains multiple numbers
    if re.search(r'\d{2,}', sender_domain):
        sender_flags.append(f"Multiple numbers in domain: {sender_domain}")
        risk_score += 0.2
    
    # Check 5: Authority impersonation detection
    # If subject or trigger analysis suggests authority claim, but using free/suspicious domain
    authority_keywords = ['ceo', 'director', 'manager', 'executive', 'president', 'officer', 'admin']
    subject_lower = subject.lower()
    
    has_authority_claim = (
        any(keyword in subject_lower for keyword in authority_keywords) or
        any(keyword in sender_name for keyword in authority_keywords) or
        trigger_analysis.get('has_authority', False)
    )
    
    if has_authority_claim and (sender_domain in free_providers or any(sender_domain.endswith(tld) for tld in suspicious_tlds)):
        sender_flags.append("⚠️ Authority impersonation: Claims authority role but uses non-corporate email")
        risk_score += 0.4  # High risk boost for impersonation
    
    # Normalize risk score to 0-1
    risk_score = min(risk_score, 1.0)
    
    if not sender_flags:
        sender_flags = ["No suspicious sender patterns detected"]
    
    return {
        "sender_domain": sender_domain,
        "sender_risk_score": round(risk_score, 3),
        "sender_flags": sender_flags
    }


def generate_risk_explanation(data: dict) -> str:
    """
    Generate human-readable risk explanation based on all analysis components
    
    Args:
        data: Dictionary containing all analysis results
        
    Returns:
        String with comprehensive risk explanation
    """
    threat_level = data["threat_level"]
    threat_type = data["threat_type"]
    ml_probability = data["ml_probability"]
    triggers = data["triggers"]
    domain_risk = data["domain_risk"]
    sender_analysis = data["sender_analysis"]
    
    # Start building explanation
    explanation_parts = []
    
    # Main classification
    explanation_parts.append(
        f"This email was classified as **{threat_level.upper()} RISK** ({threat_type})."
    )
    
    # ML probability explanation
    if ml_probability >= 0.8:
        explanation_parts.append(
            f"The machine learning model detected a {(ml_probability * 100):.1f}% fraud probability, indicating very high confidence in malicious intent."
        )
    elif ml_probability >= 0.5:
        explanation_parts.append(
            f"The ML model shows {(ml_probability * 100):.1f}% fraud probability, suggesting likely phishing patterns."
        )
    elif ml_probability >= 0.3:
        explanation_parts.append(
            f"The ML model detected {(ml_probability * 100):.1f}% fraud probability, indicating some suspicious patterns."
        )
    
    # Psychological triggers explanation
    trigger_types = []
    if triggers.get('has_urgency'):
        trigger_types.append("urgency tactics")
    if triggers.get('has_authority'):
        trigger_types.append("authority impersonation")
    if triggers.get('has_financial'):
        trigger_types.append("financial request indicators")
    if triggers.get('has_confidential'):
        trigger_types.append("secretive/confidential language")
    
    if trigger_types:
        explanation_parts.append(
            f"The email contains {', '.join(trigger_types)}, which are common manipulation tactics used in phishing attacks."
        )
    
    # Sender risk explanation
    if sender_analysis["sender_risk_score"] >= 0.4:
        explanation_parts.append(
            f"The sender email shows high-risk indicators: {', '.join(sender_analysis['sender_flags'][:2])}."
        )
    elif sender_analysis["sender_risk_score"] >= 0.2:
        explanation_parts.append(
            f"The sender domain exhibits suspicious characteristics."
        )
    
    # Domain/URL risk explanation
    if domain_risk.get("status") == "suspicious":
        explanation_parts.append(
            f"Embedded URLs show suspicious domain patterns that may lead to phishing sites."
        )
    
    # Recommendation context
    if threat_level == "High":
        explanation_parts.append(
            "IMMEDIATE ACTION REQUIRED: This email should be quarantined and the security team alerted."
        )
    elif threat_level == "Medium":
        explanation_parts.append(
            "This email requires manual review before any action is taken."
        )
    else:
        explanation_parts.append(
            "While classified as low risk, always exercise caution with unexpected emails."
        )
    
    return " ".join(explanation_parts)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
