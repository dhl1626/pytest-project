import pytest

@pytest.fixture(scope="function")
def setup_function():
    print("\n→ 准备测试环境（setup）")
    data = {"user": "admin", "token": "abc123"}
    yield data  # ⬅这里是关键！yield之前的代码是 setup，之后是teardown
    print("→ 清理测试环境（teardown）")

def test_with_fixture(setup_function):
    print(f"测试中使用数据：{setup_function}")
    assert setup_function["user"] == "admin"
    # 注意：这里不会触发teardown，直到函数结束


def test_another(setup_function):
    print(f"另一个测试: {setup_function['token']}")
    assert "abc" in setup_function["token"]