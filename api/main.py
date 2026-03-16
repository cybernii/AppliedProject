from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional
import joblib
from pathlib import Path
import sklearn

# Create the app
app = FastAPI(title="My ML API")

# Load model
try:
    MODEL_PATH = Path(__file__).resolve().parent / "model.pkl"
    model = joblib.load(MODEL_PATH)
except FileNotFoundError:
    raise RuntimeError("model.pkl not found. Train and save your model first.")

# Define input schema
class PredictionInput(BaseModel):
    feature1: float
    feature2: str

    @field_validator('feature1')
    @classmethod
    def feature1_must_be_positive(cls, v):
        if v < 0:
            raise ValueError('feature1 must be positive')
        return v

    @field_validator('feature2')
    @classmethod
    def feature2_must_be_valid_category(cls, v):
        valid = ['category_a', 'category_b', 'category_c']
        if v not in valid:
            raise ValueError(f'feature2 must be one of {valid}')
        return v

# Define output schema
class PredictionOutput(BaseModel):
    prediction: int
    status: str
    timestamp: str
    confidence: Optional[float] = None

# Health check endpoint
@app.get("/health")
def health():
    return {"status": "healthy"}

# Prediction endpoint
@app.post("/predict", response_model=PredictionOutput)
def predict(input_data: PredictionInput):
    try:
        features = [[input_data.feature1, input_data.feature2]]
        prediction = model.predict(features)

        response = {
            "prediction": int(prediction[0]),
            "status": "success",
            "timestamp": datetime.now().isoformat(),
        }

        # Add confidence if model supports it
        if hasattr(model, 'predict_proba'):
            probabilities = model.predict_proba(features)[0]
            response["confidence"] = float(max(probabilities))

        return response

    except HTTPException:
        raise
    except Exception as e:
        # scikit-learn pickle compatibility is strict across versions.
        if isinstance(e, AttributeError) and "multi_class" in str(e):
            raise HTTPException(
                status_code=500,
                detail=(
                    f"{e}. This usually means your saved model was created with a "
                    f"different scikit-learn version than the one running the API "
                    f"(runtime sklearn={sklearn.__version__}). Recreate the model "
                    f"or install the matching scikit-learn version and reload."
                ),
            )
        raise HTTPException(status_code=500, detail=str(e))

# Run with: python -m uvicorn api.main:app --reload