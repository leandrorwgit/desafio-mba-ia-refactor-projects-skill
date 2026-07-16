from src.app import create_app

def test_health():
    client = create_app().test_client()
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}

def test_list_products():
    client = create_app().test_client()
    response = client.get('/produtos')
    assert response.status_code == 200
    assert isinstance(response.get_json(), list)
