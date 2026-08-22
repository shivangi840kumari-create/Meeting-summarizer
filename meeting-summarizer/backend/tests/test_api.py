import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Meeting Summarizer API" in response.json()["message"]

def test_upload_invalid_file():
    # Test with invalid file type
    with open("test.txt", "w") as f:
        f.write("test content")
    
    with open("test.txt", "rb") as f:
        response = client.post("/api/upload", files={"file": f})
    
    assert response.status_code == 400
    assert "Invalid file format" in response.json()["detail"]
    
    # Clean up
    import os
    if os.path.exists("test.txt"):
        os.remove("test.txt")