import requests
import json
from pathlib import Path

def test_root_endpoint():
    """Test the root endpoint"""
    try:
        response = requests.get("http://127.0.0.1:8000/")
        if response.status_code == 200:
            print("✓ Root endpoint working!")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"✗ Root endpoint failed with status {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"Error testing root endpoint: {str(e)}")

def test_health_endpoint():
    """Test the health check endpoint"""
    try:
        response = requests.get("http://127.0.0.1:8000/health")
        if response.status_code == 200:
            print("✓ Health endpoint working!")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"✗ Health endpoint failed with status {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"Error testing health endpoint: {str(e)}")

if __name__ == "__main__":
    print("Testing Leaf Disease Detection API")
    print("=" * 40)
    
    print("\n1. Testing root endpoint...")
    test_root_endpoint()
    
    print("\n2. Testing health endpoint...")
    test_health_endpoint()
    
    print("\nAPI tests completed!")