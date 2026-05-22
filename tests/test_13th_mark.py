import pytest
import os

# ============== 自定义 mark ==============
@pytest.mark.smoke
@pytest.mark.api
def test_login_api():
    """冒烟 + API测试"""
    assert True

@pytest.mark.regression
@pytest.mark.ui
def test_user_profile_ui():
    """回归 + UI测试"""
    assert True

@pytest.mark.slow
@pytest.mark.api
def test_data_export_api():
    """慢速 + API测试"""
    import time
    time.sleep(2)   # 模拟耗时操作
    assert True

# ============== 内置 mark 实战 ==============
# 1. skip：无条件跳过
@pytest.mark.skip(reason="临时禁用")
def test_skip_me():
    assert False    # 不会执行

# 2. skipif：条件跳过
import sys
# sys.platform != "Linux"为条件，为真则跳过，为假则执行
@pytest.mark.skipif(sys.platform != "Linux", reason="仅 Linux 运行")
def test_linux_only():
    assert sys.platform == "win32"

# 3. xfail：预期失败（用于未修复的 Bug）
# 3. xfail：预期失败（用于未修复的 Bug）
@pytest.mark.xfail(reason="Bug #12345 未修复，预期失败")
def test_known_bug():
    assert 1 == 2  # 故意失败 → 报告中显示为 "xfail" 而非 "failed"

# 4. parametrize：已在任务5学过，此处组合使用
@pytest.mark.smoke
@pytest.mark.parametrize("username", ["admin", "guest"])
def test_login_smoke(username):
    print(f"测试用户: {username}")
    assert username in ["admin", "guest"]


# ============== 内置 mark 的深度用法 ==============
# 1. strict=True 控制 xfail 行为：
@pytest.mark.xfail(strict=True)  # 如果测试通过 → 视为 FAIL！（用于必须修复的 Bug）
def test_critical_bug():
    assert 1 == 2  # 失败 → xpass? 不，strict=True 时通过才报错

# 2. 动态 skip（运行时判断）：
def test_dynamic_skip():
    """
    os.getenv("ENABLE_FEATURE")
    获取环境变量 ENABLE_FEATURE 的值。如果环境变量不存在或为空，返回 None

    pytest.skip("特性未启用")
    在测试执行过程中主动跳过测试。提供跳过原因："特性未启用"

    动态判断逻辑
    如果 ENABLE_FEATURE 环境变量不存在或为假值 → 跳过测试
    如果 ENABLE_FEATURE 环境变量存在且为真值 → 继续执行测试

    使用场景
    功能开关控制：根据配置决定是否运行某些测试
    环境依赖检查：检查数据库、API 服务等是否可用
    条件性测试：基于运行时状态决定测试执行
    """
    # 获取环境变量 ENABLE_FEATURE 的值。如果环境变量不存在或为空，返回None
    if not os.getenv("ENABLE_FEATURE"):
        pytest.skip("特性未启用")
    assert True
# 扩展示例：
# def test_database_connection():
#     """测试数据库连接"""
#     if not is_database_available():
#         pytest.skip("数据库不可用")
#     # 执行数据库相关测试
#
#
# def test_api_endpoint():
#     """测试API端点"""
#     response = requests.get(API_URL)
#     if response.status_code == 503:
#         pytest.skip("服务暂时不可用")
#     # 继续测试


# 3. 标记继承（类级别标记自动应用到所有方法）：
@pytest.mark.ui
class TestUserProfile:
    def test_edit(self): assert True  # 自动带 ui 标签
    def test_delete(self): assert True # 自动带 ui 标签