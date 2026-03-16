import joblib
import pandas as pd

# Load your model
model = joblib.load('model.pkl')

# Test with sample data
sample = pd.DataFrame({
    'feature1': [10],
    'feature2': ['category_a']
    # Add all your features
})

# Make prediction
prediction = model.predict(sample)
print(f"Test prediction: {prediction}")
