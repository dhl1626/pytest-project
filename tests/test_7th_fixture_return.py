import pytest

@pytest.fixture
def db_connection():
    """模拟数据库连接"""
    print("Connecting to DB...")
    conn = {"status": "connected", "host": "localhost", "port": 5432}
    yield conn
    print("Closing DB connectiong...")

@pytest.fixture
def api_client(db_connection):
    """依赖 db_connection 的 fixture"""
    print("Creating API client...")
    client = {
        "base_url": "http://api.test",
        "auth_token": "token_" + str(hash(db_connection["host"]))
    }
    yield client
    print("Shutting down API client...")

def test_db_and_api(db_connection, api_client):
    assert db_connection["status"] == "connected"
    assert "token_" in api_client["auth_token"]
    print(f"DB: {db_connection}, API: {api_client}")

def test_only_api(api_client):
    assert api_client["base_url"] == "http://api.test"