# tests/test_conftest_fixtures.py
def test_project_root(project_root):
    assert "pytest_learning" in project_root

def test_temp_dir(temp_dir):
    import os
    assert os.path.exists(temp_dir)
    with open(os.path.join(temp_dir, "test.txt"), "w") as f:
        f.write("hello")
    assert os.path.exists(os.path.join(temp_dir, "test.txt"))

def test_mock_user(mock_user):
    assert mock_user["role"] == "tester"