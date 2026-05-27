"""
Psychological Manipulation Detection Module
Detects urgency, authority, and financial manipulation tactics in emails
Uses weighted scoring for more accurate risk assessment
"""

# Define manipulation keywords
URGENCY_WORDS = [
    "urgent", "immediately", "asap", "final notice", "action required",
    "expires", "deadline", "act now", "limited time", "hurry"
]

AUTHORITY_WORDS = [
    "ceo", "director", "manager", "admin", "administrator",
    "executive", "president", "officer", "supervisor"
]

FINANCIAL_KEYWORDS = [
    "transfer", "payment", "wire", "bank", "invoice",
    "account", "credit card", "verify account", "refund", "transaction"
]

# Confidential/secretive phrases that indicate suspicious behavior
CONFIDENTIAL_PHRASES = [
    "do not inform", "don't inform", "keep this confidential",
    "do not tell", "don't tell", "within 30 minutes",
    "time-sensitive", "time sensitive", "keep this between us"
]

# Weighted scores for different trigger categories
URGENCY_WEIGHT = 0.15   # Lower weight - urgency alone is less risky
AUTHORITY_WEIGHT = 0.25  # Medium weight - authority impersonation is serious
FINANCIAL_WEIGHT = 0.30  # Highest weight - financial requests are most risky


def detect_psychological_triggers(text: str) -> dict:
    """
    Detects psychological manipulation triggers in email text with weighted scoring
    
    Args:
        text: Combined email subject and body
        
    Returns:
        dict with detected triggers, weighted trigger score, and category flags
    """
    text_lower = text.lower()
    
    detected_triggers = []
    weighted_score = 0.0
    
    # Check for urgency words
    urgency_found = [word for word in URGENCY_WORDS if word in text_lower]
    has_urgency = len(urgency_found) > 0
    if urgency_found:
        detected_triggers.append(f"Urgency: {', '.join(urgency_found)}")
        # Each urgency word adds to the score
        weighted_score += len(urgency_found) * URGENCY_WEIGHT
    
    # Check for authority words
    authority_found = [word for word in AUTHORITY_WORDS if word in text_lower]
    has_authority = len(authority_found) > 0
    if authority_found:
        detected_triggers.append(f"Authority: {', '.join(authority_found)}")
        # Each authority word adds to the score
        weighted_score += len(authority_found) * AUTHORITY_WEIGHT
    
    # Check for financial keywords
    financial_found = [word for word in FINANCIAL_KEYWORDS if word in text_lower]
    has_financial = len(financial_found) > 0
    if financial_found:
        detected_triggers.append(f"Financial: {', '.join(financial_found)}")
        # Each financial keyword adds to the score
        weighted_score += len(financial_found) * FINANCIAL_WEIGHT
    
    # Check for confidential/secretive phrases (high risk indicator)
    confidential_found = [phrase for phrase in CONFIDENTIAL_PHRASES if phrase in text_lower]
    has_confidential = len(confidential_found) > 0
    if confidential_found:
        detected_triggers.append(f"Confidential/Secretive: {', '.join(confidential_found)}")
        # Confidential phrases are high risk
        weighted_score += len(confidential_found) * 0.20
    
    # Normalize trigger score to max 1.0
    # Maximum theoretical score would be if ALL triggers present
    # We normalize to ensure score stays in 0-1 range
    trigger_score = min(weighted_score, 1.0)
    
    return {
        "triggers": detected_triggers if detected_triggers else ["None detected"],
        "trigger_score": trigger_score,
        # Category flags for contextual risk boosting
        "has_urgency": has_urgency,
        "has_authority": has_authority,
        "has_financial": has_financial,
        "has_confidential": has_confidential
    }
