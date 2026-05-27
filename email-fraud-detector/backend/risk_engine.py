"""
Risk Scoring Engine
Combines ML probability and psychological triggers to calculate final risk score
Includes contextual risk boosting for intelligent threat detection
"""


def calculate_risk_score(ml_probability: float, trigger_score: float, trigger_flags: dict) -> dict:
    """
    Calculates final risk score with contextual boosting and provides threat assessment
    
    Args:
        ml_probability: Fraud probability from ML model (0-1)
        trigger_score: Weighted psychological trigger score (0-1)
        trigger_flags: Dict with category flags (has_urgency, has_authority, etc.)
        
    Returns:
        dict with risk_score, threat_level, threat_type, and recommended_action
    """
    # Base weighted combination: 70% ML, 30% triggers
    base_score = (0.7 * ml_probability) + (0.3 * trigger_score)
    
    # === CONTEXTUAL RISK BOOSTING ===
    # Certain combinations of triggers indicate highly sophisticated attacks
    boost = 0.0
    
    # Authority + Financial + Urgency = Classic CEO Fraud / BEC
    if trigger_flags.get("has_authority") and trigger_flags.get("has_financial") and trigger_flags.get("has_urgency"):
        boost += 0.25  # Major boost - this is a classic BEC pattern
    else:
        # Check for two-factor combinations
        if trigger_flags.get("has_authority") and trigger_flags.get("has_financial"):
            boost += 0.15  # Authority impersonation + money request
        
        if trigger_flags.get("has_urgency") and trigger_flags.get("has_financial"):
            boost += 0.10  # Pressure + money request
    
    # Confidential/secretive language is a red flag
    if trigger_flags.get("has_confidential"):
        boost += 0.10  # Secrecy indicates malicious intent
    
    # Apply boost and cap at 1.0
    final_score = min(base_score + boost, 1.0)
    
    # === THREAT LEVEL CLASSIFICATION ===
    # Adjusted thresholds for better detection
    if final_score >= 0.65:
        threat_level = "High"
        recommended_action = "Quarantine and alert SOC"
    elif final_score >= 0.40:
        threat_level = "Medium"
        recommended_action = "Flag for review"
    else:
        threat_level = "Low"
        recommended_action = "No immediate action"
    
    # === THREAT TYPE CLASSIFICATION ===
    # Identify the specific type of threat based on trigger patterns
    threat_type = classify_threat_type(trigger_flags)
    
    return {
        "risk_score": round(final_score, 4),
        "threat_level": threat_level,
        "threat_type": threat_type,
        "recommended_action": recommended_action
    }


def classify_threat_type(trigger_flags: dict) -> str:
    """
    Classifies the type of threat based on psychological trigger patterns
    
    Args:
        trigger_flags: Dict with category flags
        
    Returns:
        String describing the threat type
    """
    has_authority = trigger_flags.get("has_authority", False)
    has_financial = trigger_flags.get("has_financial", False)
    has_urgency = trigger_flags.get("has_urgency", False)
    has_confidential = trigger_flags.get("has_confidential", False)
    
    # Check for specific threat patterns
    if has_authority and has_financial:
        return "CEO Impersonation / BEC Attempt"
    elif has_financial and not has_authority:
        return "Payment Fraud Attempt"
    elif has_urgency and not has_financial:
        return "Pressure-based Phishing"
    elif has_confidential:
        return "Confidential Information Phishing"
    else:
        return "General Phishing Risk"
