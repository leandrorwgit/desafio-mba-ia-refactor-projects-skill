from src.app import create_app

def test_task_flow():
    client = create_app().test_client()
    assert client.get('/health').status_code == 200
    created = client.post('/tasks', json={'title': 'Auditar MVC', 'owner': 'PM'}).get_json()
    assert created['id'] == 1
    done = client.post('/tasks/1/complete').get_json()
    assert done['done'] is True
