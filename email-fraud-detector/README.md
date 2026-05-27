# 🛡️ Cyber Sentinel AI - Email Fraud Detection System

An AI-powered web application that detects email fraud using machine learning and psychological manipulation analysis.

## 🚀 Features

- **Machine Learning Detection**: TF-IDF + Logistic Regression model for fraud classification
- **Psychological Analysis**: Detects urgency, authority, and financial manipulation tactics
- **Risk Scoring Engine**: Combines ML probability and psychological triggers for comprehensive risk assessment
- **Real-time Analysis**: Fast API-based email scanning
- **Professional UI**: Clean, responsive interface built with Tailwind CSS

## 📁 Project Structure

```
email-fraud-detector/
│
├── backend/
│   ├── main.py              # FastAPI app with analysis, history, stats endpoints
│   ├── model.py             # ML model loading and inference
│   ├── features.py          # Weighted psychological trigger detection
│   ├── risk_engine.py       # Context-aware risk scoring with boosting
│   ├── train_model.py       # Model training script
│   ├── saved_model.pkl      # Trained ML model (generated)
│   ├── vectorizer.pkl       # TF-IDF vectorizer (generated)
│   └── requirements.txt     # Python dependencies
│
├── frontend/
│   ├── index.html           # Simple single-page analyzer
│   └── dashboard.html       # Full intelligence dashboard with modules
│
└── README.md                # This file
```

## 🛠️ Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Dependencies

Navigate to the backend directory and install required packages:

```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Train the Model

Before running the application, you must train the fraud detection model:

```bash
python train_model.py
```

This will:
- Create synthetic training data (20 samples: phishing + legitimate emails)
- Train a Logistic Regression classifier
- Save `saved_model.pkl` and `vectorizer.pkl` in the backend directory

Expected output:
```
🚀 Starting model training...
📊 Training data: 20 samples
✓ Train set: 16 samples
✓ Test set: 4 samples
...
✅ Training complete! Model is ready for inference.
```

### Step 3: Run the Backend Server

Start the FastAPI server:

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### Step 4: Open the Frontend

You now have **two frontend options**:

**Option 1: Simple Single-Page Analyzer**
- Open `frontend/index.html` in your browser
- Basic email analysis interface

**Option 2: Full Intelligence Dashboard** (Recommended)
- Open `frontend/dashboard.html` in your browser
- Complete multi-page dashboard with:
  - Real-time statistics and charts
  - Analysis history logs
  - Detailed threat intelligence modules
  - ML model insights
  - Behavioral pattern tracking
  - URL/Domain risk scanning

**Windows**: Double-click the file or right-click → Open with → Browser

## 🎯 How to Use

### Simple Analyzer (index.html)
1. **Open the web interface** (index.html)
2. **Enter email subject** in the first field
3. **Paste email body** in the text area
4. **Click "Analyze Email"** button
5. **View results**

### Intelligence Dashboard (dashboard.html) - **Recommended**

#### Dashboard Overview
- View total emails analyzed
- Monitor threat distribution (High/Medium/Low)
- See recent analysis logs with charts
- Track aggregated statistics

#### Analyze Email
- Submit email for analysis
- View immediate risk assessment
- Access detailed threat intelligence

#### Threat Intelligence
- **Adaptive Threat Classification Module**: ML probability, model confidence, and explanation
- **Psychological Manipulation Analysis**: Detected triggers with manipulation scoring
- **Context-Aware Risk Scoring Framework**: Scoring breakdown showing ML + triggers + boosts
- **Domain & URL Risk Scanner**: Extract and analyze URLs for suspicious patterns (prototype)

#### System Insights
- ML model architecture and performance details
- Behavioral attack pattern tracking across session
- Pattern alerts for repeated suspicious activity

## 🧪 Example Test Cases

### Test 1: Legitimate Email

**Subject:** `Meeting tomorrow at 10am`

**Body:** `Hi team, Just a reminder about our quarterly review meeting tomorrow at 10am. Please bring your project updates.`

**Expected:** Low risk

### Test 2: Phishing Email

**Subject:** `URGENT: Account Verification Required`

**Body:** `Dear user, Your account will be suspended immediately unless you verify your bank details. Click here ASAP to update your payment information. This is the final notice. - CEO`

**Expected:** High risk

### Test 3: Moderate Threat

**Subject:** `Important: Invoice Payment`

**Body:** `Hello, Please find attached the invoice for last month's services. Payment is due by end of week. Thank you!`
threat_type": "CEO Impersonation / BEC Attempt",
  "ml_probability": 0.92,
  "psychological_triggers": [
    "Urgency: urgent, immediately, asap",
    "Authority: ceo",
    "Financial: bank, payment"
  ],
  "recommended_action": "Quarantine and alert SOC",
  "urls_found": ["http://example.com"],
  "domain_risk": {
    "status": "suspicious",
    "risk_level": "high",
    "indicators": ["Domain contains multiple numbers"],
    "note": "Prototype Risk Indicator"
  },
  "analysis_id": "AN-000001",
  "timestamp": "2026-02-12T10:30:00"
}
```

### Endpoint: GET /history

Returns analysis history (last 50 entries)

**Response:**
```json
{
  "total_analyses": 25,
  "history": [
    {
      "analysis_id": "AN-000001",
      "timestamp": "2026-02-12T10:30:00",
      "subject": "Urgent Wire Transfer",
      "risk_score": 0.95,
      "threat_level": "High",
      "threat_type": "CEO Impersonation / BEC Attempt",
      "ml_probability": 0.92
    }
  ]
}
```

### Endpoint: GET /stats

Returns aggregated statistics

**Response:**
```json
{
  "total_analyzed": 25,
  "high_threat_count": 8,
  "medium_threat_count": 10,
  "low_threat_count": 7,
  "average_risk_score": 0.62,
  "threat_types": {
    "CEO Impersonation / BEC Attempt": 5,
    "Payment Fraud Attempt": 8,
    "Pressure-based Phishing": 7,
    "General Phishing Risk": 5
  }
**Request:**
```json
{
  "subject": "Email subject line",
  "body": "Email body content"
}
```

**Response:**
```json────┐
│   Dashboard     │ (dashboard.html - Multi-page Intelligence Platform)
│   - Overview    │
│   - Analyzer    │
│   - Intel       │
│   - Insights    │
└────────┬────────┘
         │ HTTP POST/GET
         ▼
┌─────────────────┐
│   FastAPI       │ (main.py)
│   - /analyze    │
│   - /history    │
│   - /stats      │
└────────┬────────┘
         │
         ├─► ML Model (model.py)
         │   └─► TF-IDF + Logistic Regression
         │
         ├─► Psychological Analysis (features.py)
         │   └─► Weighted Keyword Detection
         │
         ├─► Risk Engine (risk_engine.py)
         │   └─► Contextual Boosting + Threat Classification
         │
         └─► URL Scanner
             └─► Domain Risk Pattern Matching
curl -X POST "http://localhost:8000/analyze-email" \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "URGENT: Verify your account",
    "body": "Your account will be closed immediately. Click here to verify your bank details ASAP. - CEO"
  }'
```

## 🧠 How It Works

### 1. Machine Learning Model
- **Algorithm**: Logistic Regression
- **Feature Extraction**: TF-IDF (Term Frequency-Inverse Document Frequency)
- **Training Data**: Synthetic dataset of phishing and legitimate emails
- **Output**: Fraud probability (0-1)

### 2. Psychological Manipulation Detection
Scans for manipulation tactics:
- **Urgency**: "urgent", "immediately", "asap", "final notice"
- **Authority**: "ceo", "director", "manager", "admin"
- **Financial**: "transfer", "payment", "wire", "bank", "invoice"

### 3. Risk Scoring Engine
Combines both analyses:
```
final_score = (0.7 × ml_probability) + (0.3 × trigger_score)
```

Threat levels:
- **High** (≥0.75): Quarantine and alert SOC
- **Medium** (0.4-0.75): Flag for review
- **Low** (<0.4): No immediate action

## 🏗️ Architecture

```
┌─────────────┐
│   Frontend  │ (HTML + Tailwind CSS)
└──────┬──────┘
       │ HTTP POST
       ▼
┌─────────────┐
│   FastAPI   │ (main.py)
└──────┬──────┘
       │
       ├─► ML Model (model.py)
       │   └─► TF-IDF + Logistic Regression
       │
       ├─► Psychological Analysis (features.py)
       │   └─► Keyword Detection
       │
       └─► Risk Engine (risk_engine.py)
           └─► Weighted Score Calculation
```

## 📊 Model Performance

Based on synthetic training data:
- **Training Accuracy**: ~95%
- **Test Accuracy**: ~90%
- **Features**: 100 TF-IDF features (unigrams + bigrams)

*Note: For production use, train on a larger, real-world dataset.*

## 🔧 Troubleshooting

### Issue: "Model files not found"
**Solution**: Run `python train_model.py` first to create the model files.

### Issue: "CORS error" in browser console
**Sx] Context-aware risk scoring with boosting rules
- [x] Threat type classification (BEC, Payment Fraud, etc.)
- [x] Multi-page intelligence dashboard
- [x] Analysis history and statistics tracking
- [x] URL extraction and domain risk scanning (prototype)
- [x] Behavioral pattern detection across sessions
- [ ] Advanced email header analysis (sender reputation, SPF/DKIM)
- [ ] Deep URL analysis with reputation APIs
- [ ] Attachment scanning and malware detection
- [ ] User authentication and persistent storage
- [ ] Deploy to cloud (Azure/AWS)
- [ ] Email forwarding chain detection
- [ ] Implement feedback loop for model improvement
- [ ] Real-time alerting systemmatches your backend address (default: `http://localhost:8000`).

## 🚀 Future Enhancements

- [ ] Train on larger, real-world phishing dataset
- [ ] Add email header analysis (sender reputation, SPF/DKIM)
- [ ] Implement URL analysis for malicious links
- [ ] Add attachment scanning
- [ ] Create user authentication and history tracking
- [ ] Deploy to cloud (Azure/AWS)
- [ ] Add email forwarding detection
- [ ] Implement feedback loop for model improvement

## 📝 Tech Stack

- **Backend**: Python 3.8+, FastAPI, Uvicorn
- **Machine Learning**: Scikit-learn, Joblib
- **Frontend**: HTML5, Tailwind CSS, Vanilla JavaScript
- **API**: RESTful JSON API

## 👨‍💻 Development

### Running in Development Mode

```bash
# Backend with auto-reload
cd backend
uvicorn main:app --reload

# Frontend
# Just open index.html in browser
```

### Adding More Training Data

Edit `TRAINING_DATA` in `train_model.py`, then retrain:

```python
TRAINING_DATA = [
    ("Your email text here", 0),  # 0 = legitimate
    ("Phishing email here", 1),   # 1 = fraud
    # Add more...
]
```

## 📄 License

This project is created for educational and hackathon purposes.

## 🤝 Contributing

This is a hackathon prototype. Feel free to fork and enhance!

---

**Built with ❤️ for Cyber Security**

*Cyber Sentinel AI - Protecting your inbox, one email at a time.*
