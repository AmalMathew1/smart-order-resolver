# SmartOrderResolver — Project Specification

## Context for Claude Code

You are building a Python project called **SmartOrderResolver** — an intelligent order complaint resolution system built in early 2021 for an e-commerce platform serving Indonesian B2B and B2C clients processing 100K+ orders. This was built during the developer's time as Technical Lead at KeyValue Software Systems, India (Aug 2019 – Sep 2021).

**CRITICAL: Every library, version, and technique must reflect the Python/ML ecosystem as of February 2021. Do NOT use any library or version released after March 2021. This means NO LangChain, NO OpenAI API, NO ChatGPT, NO transformers-based chatbots, NO Hugging Face pipelines for this. The approach is classical NLP + ML classification.**

---

## 1. Project Overview

### Problem Statement

The e-commerce platform receives thousands of customer complaints daily. Common complaints include:

- Tracking URL is missing for a shipped order
- Delivery address is wrong (customer entered incorrectly)
- Phone number is wrong (customer wants to update it)
- Order cancellation requests
- Payment status inquiries
- Refund requests
- Product exchange requests
- Delivery delay complaints

Previously, customers sent emails which were manually triaged by support agents. This was slow, error-prone, and didn't scale.

### Solution

SmartOrderResolver is an intelligent complaint resolution system that:

1. **Phase 1 — Intent Classification & Logging**: Accepts customer complaint messages, extracts the intent (what needs to be done) and entities (order ID, phone number, address, etc.), and creates structured resolution tickets.
2. **Phase 2 — Auto-Resolution**: For automatable intents (e.g., update phone number, provide tracking URL), the system calls the Order API directly to resolve the complaint. Non-automatable intents are flagged for manual intervention with a clean summary.

---

## 2. Technology Stack (All 2021-era)

### Python Version
- **Python 3.8** (widely used in production in early 2021)

### Core Dependencies (pin these exact versions in requirements.txt)

```
# NLP & ML
spacy==3.0.5
scikit-learn==0.24.1
nltk==3.5
joblib==1.0.1

# Web Framework
flask==1.1.2
flask-restful==0.3.8

# Data
pandas==1.2.2
numpy==1.20.1

# Database
sqlalchemy==1.3.23
alembic==1.5.4
psycopg2-binary==2.8.6

# HTTP Client (for Order API calls)
requests==2.25.1

# Configuration
python-dotenv==0.15.0

# Logging
python-json-logger==2.0.1

# Testing
pytest==6.2.2
pytest-cov==2.11.1
responses==0.12.1

# Linting
flake8==3.8.4
```

### spaCy Model
- `en_core_web_sm==3.0.0` (English small model for tokenization, NER, POS tagging)

### Why These Libraries (2021 Context)

- **spaCy 3.0** — Released Jan 2021, was the cutting-edge NLP library. Used for text preprocessing, tokenization, and entity extraction (order IDs, phone numbers, addresses).
- **scikit-learn 0.24** — The go-to for classical ML classification. We use TF-IDF vectorization + LinearSVC (Support Vector Classification) for intent classification. This was the standard production approach before LLMs took over.
- **NLTK 3.5** — Used for additional text preprocessing (stopword removal, stemming) alongside spaCy.
- **Flask 1.1** — Lightweight REST framework, standard choice for Python microservices in 2021.
- **SQLAlchemy 1.3** — ORM for PostgreSQL, storing complaint tickets and resolution logs.
- **Rasa was considered** but was overkill for this use case — we only needed intent classification + entity extraction, not a full dialogue management system.

---

## 3. Project Structure

```
smart-order-resolver/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── requirements.txt
├── setup.py
├── .env.example
├── .flake8
├── .gitignore
├── Makefile
│
├── config/
│   ├── __init__.py
│   └── settings.py                  # App configuration from env vars
│
├── app/
│   ├── __init__.py
│   ├── main.py                      # Flask app factory
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py                # API endpoint definitions
│   │   └── schemas.py               # Request/response validation
│   │
│   ├── nlp/
│   │   ├── __init__.py
│   │   ├── preprocessor.py          # Text cleaning, normalization
│   │   ├── intent_classifier.py     # TF-IDF + LinearSVC intent classification
│   │   ├── entity_extractor.py      # Extract order_id, phone, address, etc.
│   │   └── pipeline.py              # Orchestrates preprocessing → classification → extraction
│   │
│   ├── resolver/
│   │   ├── __init__.py
│   │   ├── resolution_engine.py     # Routes intents to handlers
│   │   ├── handlers/
│   │   │   ├── __init__.py
│   │   │   ├── base_handler.py      # Abstract handler interface
│   │   │   ├── tracking_handler.py  # Fetch & provide tracking URL
│   │   │   ├── phone_update_handler.py    # Update phone number via API
│   │   │   ├── address_update_handler.py  # Update address via API
│   │   │   ├── cancel_order_handler.py    # Cancel order via API
│   │   │   ├── refund_handler.py          # Flag for manual (refunds need approval)
│   │   │   ├── exchange_handler.py        # Flag for manual
│   │   │   └── escalation_handler.py      # Generic manual escalation
│   │   └── order_api_client.py      # HTTP client for Order Management API
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── complaint.py             # Complaint SQLAlchemy model
│   │   ├── resolution_log.py        # Resolution audit trail
│   │   └── enums.py                 # Intent types, resolution statuses
│   │
│   └── utils/
│       ├── __init__.py
│       ├── logger.py                # Structured JSON logging
│       └── exceptions.py            # Custom exception classes
│
├── ml/
│   ├── train_intent_model.py        # Training script for intent classifier
│   ├── evaluate_model.py            # Model evaluation with metrics
│   └── models/                      # Serialized trained models (.joblib)
│       └── .gitkeep
│
├── data/
│   ├── training/
│   │   ├── intents.json             # Labeled training data
│   │   └── entities.json            # Entity annotation examples
│   ├── sample_complaints.json       # Sample complaints for demo/testing
│   └── README.md                    # Data format documentation
│
├── migrations/                      # Alembic DB migrations
│   ├── env.py
│   ├── alembic.ini
│   └── versions/
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py                  # Shared fixtures
│   ├── test_preprocessor.py
│   ├── test_intent_classifier.py
│   ├── test_entity_extractor.py
│   ├── test_pipeline.py
│   ├── test_resolution_engine.py
│   ├── test_handlers.py
│   ├── test_api.py
│   └── test_order_api_client.py
│
├── docs/
│   ├── architecture.md              # System architecture documentation
│   ├── intent_taxonomy.md           # All supported intents with examples
│   └── api_reference.md             # REST API documentation
│
└── scripts/
    ├── seed_training_data.py        # Generate initial training dataset
    └── run_demo.py                  # Interactive demo without server
```

---

## 4. Intent Taxonomy

Define these intents with example training phrases:

```json
{
  "intents": [
    {
      "intent": "tracking_missing",
      "examples": [
        "Where is my tracking URL for order #12345?",
        "I placed order 67890 but never got a tracking link",
        "My order was shipped but I can't track it",
        "No tracking information available for my order",
        "I need the tracking details for order ORD-2021-4455"
      ],
      "automatable": true,
      "resolution": "Fetch tracking URL from order system and return to customer"
    },
    {
      "intent": "update_phone",
      "examples": [
        "I entered the wrong phone number on order #12345, it should be 081234567890",
        "Please change my contact number for order 67890",
        "Wrong phone number on my delivery, need to update to 087654321",
        "Can you update the phone number for ORD-2021-1234?",
        "My phone number is incorrect on the order"
      ],
      "automatable": true,
      "resolution": "Update phone number via Order API"
    },
    {
      "intent": "update_address",
      "examples": [
        "I put the wrong delivery address for order #12345",
        "Need to change shipping address for my order",
        "Wrong address on order 67890, correct address is Jl. Sudirman No. 45",
        "Please update delivery location for ORD-2021-5566",
        "Address correction needed for my recent order"
      ],
      "automatable": true,
      "resolution": "Update address via Order API (only if order status is pre-shipment)"
    },
    {
      "intent": "cancel_order",
      "examples": [
        "I want to cancel order #12345",
        "Please cancel my order 67890",
        "Cancel ORD-2021-7788 immediately",
        "I changed my mind, cancel the order",
        "Don't want this order anymore, please cancel"
      ],
      "automatable": true,
      "resolution": "Cancel order via API (only if status allows cancellation)"
    },
    {
      "intent": "refund_request",
      "examples": [
        "I want a refund for order #12345",
        "Product was damaged, need my money back",
        "Please refund order 67890",
        "I returned the item, where is my refund?",
        "Request refund for defective product"
      ],
      "automatable": false,
      "resolution": "Flag for manual review — refunds require approval"
    },
    {
      "intent": "exchange_request",
      "examples": [
        "I want to exchange the product from order #12345",
        "Wrong size received, need to exchange",
        "Can I swap this for a different color?",
        "Product exchange request for order 67890",
        "Received wrong item, want to exchange"
      ],
      "automatable": false,
      "resolution": "Flag for manual review — exchanges require logistics coordination"
    },
    {
      "intent": "delivery_delay",
      "examples": [
        "My order #12345 is late, where is it?",
        "Delivery was supposed to arrive yesterday",
        "Order 67890 has been delayed for a week",
        "When will my package arrive?",
        "Still waiting for delivery of ORD-2021-9900"
      ],
      "automatable": false,
      "resolution": "Flag for manual review — fetch tracking info and escalate to logistics"
    },
    {
      "intent": "payment_inquiry",
      "examples": [
        "Was my payment received for order #12345?",
        "Payment status for order 67890",
        "I paid but order shows unpaid",
        "Double charged for my order",
        "Payment confirmation needed"
      ],
      "automatable": false,
      "resolution": "Flag for manual review — payment issues require finance team"
    }
  ]
}
```

Generate at least **50 examples per intent** in the training data (total 400+ labeled samples). Use variations in phrasing, include Indonesian order ID formats, and mix formal/informal language.

---

## 5. Core Component Specifications

### 5.1 Text Preprocessor (`app/nlp/preprocessor.py`)

```python
"""
Responsibilities:
- Lowercase normalization
- Remove special characters (preserve order IDs and phone numbers)
- Tokenization via spaCy
- Stopword removal (NLTK stopwords)
- Lemmatization via spaCy

Input: raw complaint text (str)
Output: cleaned text (str)
"""
```

### 5.2 Intent Classifier (`app/nlp/intent_classifier.py`)

```python
"""
Approach: TF-IDF + LinearSVC (standard 2021 production approach)

Pipeline:
1. TfidfVectorizer(max_features=5000, ngram_range=(1, 2), sublinear_tf=True)
2. LinearSVC(C=1.0, class_weight='balanced', max_iter=10000)

Wrapped in sklearn Pipeline for clean serialization.

Methods:
- train(texts, labels) -> None  (fits and saves model via joblib)
- predict(text) -> dict with {intent, confidence}
- evaluate(texts, labels) -> dict with {accuracy, precision, recall, f1, confusion_matrix}

Model serialization: joblib.dump / joblib.load
Model file: ml/models/intent_classifier.joblib

The classifier returns a confidence score. If confidence < 0.6, the intent
is classified as "unknown" and flagged for manual review.
"""
```

### 5.3 Entity Extractor (`app/nlp/entity_extractor.py`)

```python
"""
Uses spaCy NER + regex patterns to extract:

- order_id: regex pattern r'(?:order\s*#?\s*|ORD-\d{4}-?)(\d{4,10})'
             and variations like '#12345', 'order 12345', 'ORD-2021-1234'
- phone_number: regex for Indonesian phone format r'(?:0|\+62)\d{9,12}'
- address: spaCy NER (GPE, LOC entities) + heuristic for Indonesian addresses
           (look for "Jl.", "Jalan", "No.", "RT/RW", "Kecamatan", etc.)
- email: standard email regex

Returns: dict of extracted entities
{
    "order_id": "12345" or None,
    "phone_number": "081234567890" or None,
    "address": "Jl. Sudirman No. 45, Jakarta" or None,
    "email": "customer@email.com" or None
}
"""
```

### 5.4 NLP Pipeline (`app/nlp/pipeline.py`)

```python
"""
Orchestrates the full NLP flow:

1. Preprocess the raw complaint text
2. Classify intent using trained model
3. Extract entities from original text (not preprocessed — preserve original values)
4. Return structured result:

{
    "original_text": "...",
    "cleaned_text": "...",
    "intent": {
        "label": "update_phone",
        "confidence": 0.87
    },
    "entities": {
        "order_id": "12345",
        "phone_number": "081234567890",
        "address": null,
        "email": null
    },
    "requires_manual_review": false
}
"""
```

### 5.5 Resolution Engine (`app/resolver/resolution_engine.py`)

```python
"""
Routes classified complaints to appropriate handlers.

Flow:
1. Receive NLP pipeline output
2. Check if intent is automatable AND confidence >= 0.6
3. If automatable: dispatch to specific handler (e.g., PhoneUpdateHandler)
4. If not automatable OR low confidence: dispatch to EscalationHandler
5. Log resolution attempt in database

Handler mapping:
    "tracking_missing"  -> TrackingHandler
    "update_phone"      -> PhoneUpdateHandler
    "update_address"    -> AddressUpdateHandler
    "cancel_order"      -> CancelOrderHandler
    "refund_request"    -> EscalationHandler (manual)
    "exchange_request"  -> EscalationHandler (manual)
    "delivery_delay"    -> EscalationHandler (manual)
    "payment_inquiry"   -> EscalationHandler (manual)
    "unknown"           -> EscalationHandler (manual)
"""
```

### 5.6 Handler Base Class (`app/resolver/handlers/base_handler.py`)

```python
"""
Abstract base class for all resolution handlers.

class BaseHandler(ABC):
    @abstractmethod
    def can_resolve(self, complaint_data: dict) -> bool:
        # Check if this handler has enough data to auto-resolve
        # e.g., PhoneUpdateHandler needs order_id AND new phone_number
        pass

    @abstractmethod
    def resolve(self, complaint_data: dict) -> ResolutionResult:
        # Attempt resolution, return result
        pass

ResolutionResult:
    status: "resolved" | "partially_resolved" | "escalated"
    message: str  (human-readable summary for support agent)
    actions_taken: list[str]
    requires_manual_followup: bool
"""
```

### 5.7 Order API Client (`app/resolver/order_api_client.py`)

```python
"""
HTTP client for the Order Management System API.
Uses requests library.

In the GitHub project, this uses a MOCK implementation that simulates
API responses. The real API integration details are not included
(proprietary). The mock returns realistic responses.

Endpoints simulated:
    GET  /orders/{order_id}           -> Order details
    GET  /orders/{order_id}/tracking  -> Tracking info
    PATCH /orders/{order_id}/phone    -> Update phone
    PATCH /orders/{order_id}/address  -> Update address
    POST /orders/{order_id}/cancel    -> Cancel order

Each method includes:
- Request validation
- Timeout handling (5s default)
- Retry logic (3 attempts with exponential backoff)
- Structured error responses
"""
```

---

## 6. API Endpoints

```
POST /api/v1/complaints
    Body: { "message": "...", "customer_id": "..." }
    Response: {
        "complaint_id": "...",
        "intent": "update_phone",
        "confidence": 0.87,
        "entities": {...},
        "resolution": {
            "status": "resolved",
            "message": "Phone number updated successfully for order #12345",
            "actions_taken": ["phone_number_updated"],
            "requires_manual_followup": false
        }
    }

GET /api/v1/complaints/{complaint_id}
    Response: Full complaint details with resolution history

GET /api/v1/complaints?status=escalated&page=1&per_page=20
    Response: Paginated list of complaints (for support agent dashboard)

GET /api/v1/health
    Response: { "status": "healthy", "model_loaded": true, "version": "1.0.0" }
```

---

## 7. Database Models

### Complaint

```
id: UUID (primary key)
customer_id: str
original_message: text
cleaned_message: text
intent: str (enum)
intent_confidence: float
entities: JSON
status: str (enum: "pending", "auto_resolved", "escalated", "manually_resolved")
resolution_summary: text (nullable)
created_at: datetime
updated_at: datetime
resolved_at: datetime (nullable)
```

### ResolutionLog

```
id: UUID (primary key)
complaint_id: UUID (foreign key)
handler_name: str
action: str
result: str (enum: "success", "failure", "skipped")
error_message: text (nullable)
api_response: JSON (nullable)
created_at: datetime
```

---

## 8. Testing Strategy

### Unit Tests
- **test_preprocessor.py**: Test text cleaning, edge cases (empty string, special chars, unicode)
- **test_intent_classifier.py**: Test model training, prediction, confidence thresholds, unknown intent handling
- **test_entity_extractor.py**: Test order ID extraction (various formats), phone number extraction (Indonesian formats), address extraction
- **test_pipeline.py**: Test end-to-end NLP pipeline with sample complaints
- **test_resolution_engine.py**: Test routing logic, handler selection, confidence-based escalation
- **test_handlers.py**: Test each handler's can_resolve and resolve methods with mocked API
- **test_api.py**: Test Flask endpoints with test client
- **test_order_api_client.py**: Test API client with mocked HTTP responses (using `responses` library)

### Running Tests
```bash
# All tests
pytest tests/ -v --cov=app --cov-report=term-missing

# Specific module
pytest tests/test_intent_classifier.py -v
```

All tests must pass without any external dependencies (no database, no real API, no Kafka). Use SQLite in-memory for DB tests, mock all HTTP calls.

---

## 9. Training the Model

```bash
# Generate/seed training data
python scripts/seed_training_data.py

# Train the intent classifier
python ml/train_intent_model.py

# Evaluate model performance
python ml/evaluate_model.py
```

The training script should:
1. Load labeled data from `data/training/intents.json`
2. Preprocess all texts
3. Split 80/20 train/test
4. Train TF-IDF + LinearSVC pipeline
5. Print classification report (precision, recall, F1 per intent)
6. Save model to `ml/models/intent_classifier.joblib`

Target metrics: **>90% accuracy** on test set (achievable with 400+ samples and LinearSVC).

---

## 10. Interactive Demo

```bash
# Run interactive CLI demo (no server needed)
python scripts/run_demo.py
```

The demo script should:
1. Load the trained model
2. Accept complaint text input from terminal
3. Show: detected intent, confidence, extracted entities
4. Show: resolution action taken or escalation message
5. Loop until user types "quit"

---

## 11. README.md Structure

Write a professional README with:

1. **Project title & one-line description**: "SmartOrderResolver — Intelligent complaint resolution system for e-commerce platforms"
2. **Problem & Solution**: Brief description (4-5 sentences)
3. **Architecture diagram**: ASCII art showing the flow: Customer Message → Preprocessor → Intent Classifier → Entity Extractor → Resolution Engine → (Auto-resolve via API OR Escalate for Manual Review)
4. **Tech Stack**: List with brief justification
5. **Quick Start**: How to install, train model, and run
6. **API Documentation**: Endpoint summary
7. **Intent Taxonomy**: Table of supported intents
8. **Project Structure**: Tree view
9. **Testing**: How to run tests
10. **Model Performance**: Sample classification report
11. **Future Improvements**: Mention potential for transformer-based models, multi-language support, feedback loop for model retraining

---

## 12. Git Configuration

### .gitignore
```
__pycache__/
*.py[cod]
*.egg-info/
dist/
build/
.eggs/
*.egg
.env
*.joblib
.pytest_cache/
.coverage
htmlcov/
*.db
venv/
.idea/
.vscode/
```

Note: The trained model file (`.joblib`) is gitignored. The README should instruct users to run the training script after cloning.

### GitHub Actions CI (`.github/workflows/ci.yml`)
```yaml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.8]
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: ${{ matrix.python-version }}
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          python -m spacy download en_core_web_sm
      - name: Lint
        run: flake8 app/ tests/
      - name: Train model
        run: python ml/train_intent_model.py
      - name: Test
        run: pytest tests/ -v --cov=app
```

---

## 13. Important Notes for Building

1. **Everything must run standalone** — no Docker, no PostgreSQL, no external APIs needed to clone and test. Use SQLite for local dev, mock the Order API.
2. **Pin all versions** — the `requirements.txt` must have exact versions, all from early 2021.
3. **No modern LLM patterns** — no embeddings, no vector databases, no OpenAI, no transformers. This is classical NLP/ML.
4. **Indonesian e-commerce context** — order ID formats, phone numbers (starting with 08 or +62), Indonesian address patterns (Jalan, RT/RW, Kelurahan, Kecamatan).
5. **Production-quality code** — proper logging, error handling, type hints (Python 3.8 style), docstrings, clean separation of concerns.
6. **The git history should look natural** — if possible, make meaningful commits (initial project setup, add NLP pipeline, add resolution engine, add API layer, add tests, add CI, add documentation).
7. **Include a Makefile** for common commands (install, train, test, lint, run).

---

## 14. Makefile

```makefile
.PHONY: install train test lint run demo clean

install:
	pip install -r requirements.txt
	python -m spacy download en_core_web_sm

train:
	python ml/train_intent_model.py

evaluate:
	python ml/evaluate_model.py

test:
	pytest tests/ -v --cov=app --cov-report=term-missing

lint:
	flake8 app/ tests/

run:
	python -m app.main

demo:
	python scripts/run_demo.py

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache .coverage htmlcov *.egg-info
```

---

## Summary

Build this complete project following the structure and specifications above. Every file should be production-quality, well-documented, and testable. The project should demonstrate senior engineering skills: clean architecture, proper error handling, comprehensive testing, and thoughtful documentation. All libraries and approaches must be consistent with early 2021 Python ecosystem.
