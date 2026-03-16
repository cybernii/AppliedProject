# ML Prediction App

AIE1014 — AI Applied Project Course

## Team

- Member 1 (role)
- Member 2 (role)
- Member 3 (role)

## Project Description

This application predicts outcomes using a trained Logistic Regression model.
Users can enter data through a web interface and receive predictions instantly.

## Project Structure

```
AppliedProject/
├── api/
│   ├── main.py          # FastAPI application
│   └── model.pkl        # Trained ML model
├── app_ui.py            # Streamlit user interface
├── test_api.py          # Integration tests
├── requirements.txt     # Dependencies
└── README.md            # This file
```

## Quick Start

### Prerequisites

- Python 3.8+

### Installation

```bash
git clone [your-repo-url]
cd AppliedProject
python -m pip install -r requirements.txt
```

### Running the Application

**Terminal 1 — Start the API:**

```bash
python -m uvicorn api.main:app --reload
```

API runs at: http://localhost:8000

**Terminal 2 — Start the UI:**

```bash
streamlit run app_ui.py
```

UI opens at: http://localhost:8501

### Running Tests

```bash
python test_api.py
```

## API Endpoints

| Endpoint | Method | Description       |
| -------- | ------ | ----------------- |
| /health  | GET    | Health check      |
| /predict | POST   | Make a prediction |
| /info    | GET    | Model information |

### Example Request

```json
POST /predict
{
  "feature1": 10.0,
  "feature2": "category_a"
}
```

### Example Response

```json
{
  "prediction": 1,
  "status": "success",
  "confidence": 0.905,
  "timestamp": "2026-03-18T12:00:00"
}
```

## Error Codes

- 200: Success
- 422: Missing or invalid input fields
- 500: Server/model error

## Known Issues

- Model uses generic feature names (feature1, feature2) — to be updated with real project features

## Milestone 4

Due: Wednesday, March 25, 2026 at 12:30 PM
Submission: Moodle → Team[X]\_Milestone4
