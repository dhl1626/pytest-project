import pytest

# 浏览器 fixture（参数化）
@pytest.fixture(params=["chrome", "firefox"])
def browser(request):
    return request.param

# 用户角色 fixture（参数化）
@pytest.fixture(params=["admin", "user", "guest"])
def role(request):
    return request.param

# 组合参数化：浏览器 × 角色
@pytest.mark.parametrize("browser,role", [
    ("chrome", "admin"),
    ("chrome", "user"),
    ("firefox", "guest"),
], indirect=True)  # indirect=True 表示参数是 fixture 名，不是普通参数
def test_permission(browser, role):
    """测试不同浏览器+角色的权限组合"""
    print(f"测试 {browser} 浏览器下 {role} 角色的权限")
    # 模拟权限逻辑
    if role == "admin":
        assert True
    elif role == "user" and browser == "chrome":
        assert True
    else:
        assert False

"""组合爆炸？ 实际项目中可用 pytest_generate_tests 钩子动态生成参数，避免硬编码"""