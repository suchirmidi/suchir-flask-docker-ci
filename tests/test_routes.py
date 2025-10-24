
import pytest
from app import app

@pytest.fixture
def client():
    app.testing = True
    return app.test_client()

def test_home_ok(client):
    assert client.get('/').status_code == 200

def test_projects_ok(client):
    assert client.get('/projects').status_code == 200
