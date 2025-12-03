import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True

    with app.test_client() as client:
        yield client

def test_index(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Welcome' in response.data  # Adjust based on actual content in index.html

def test_404(client):
    response = client.get('/nonexistent')
    assert response.status_code == 404
    assert b'Page Not Found' in response.data  # Adjust based on actual content in 404.html