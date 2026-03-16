import requests

BASE_URL = 'http://localhost:8000'

# Test 1: Health check
print("Testing /health...")
response = requests.get(f'{BASE_URL}/health')
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")
print()

# Test 2: Valid prediction
print("Testing /predict (valid)...")
response = requests.post(f'{BASE_URL}/predict', json={'feature1': 10, 'feature2': 'category_a'})
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")
print()

# Test 3: Empty request
print("Testing /predict (empty)...")
response = requests.post(f'{BASE_URL}/predict', json={})
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")
print()

# Test 4: Missing feature2
print("Testing /predict (missing feature2)...")
response = requests.post(f'{BASE_URL}/predict', json={'feature1': 10})
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}")