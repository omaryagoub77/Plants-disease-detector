import requests
import json

def test_root_endpoint():
    """Test the root endpoint"""
    try:
        response = requests.get("http://localhost:8000/")
        if response.status_code == 200:
            print("✓ Root endpoint working!")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"✗ Root endpoint failed with status {response.status_code}")
    except Exception as e:
        print(f"Error testing root endpoint: {str(e)}")

if __name__ == "__main__":
    print("Testing root endpoint...")
    test_root_endpoint()