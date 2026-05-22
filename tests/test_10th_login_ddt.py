# DDT：数据驱动测试
import pytest

# 从外部文件/数据库读取测试数据（模拟）
test_data = [   # 第三列的布尔值为输入账号密码后的期望结果
    ("valid_user", "valid_pass", True),   # 正常登录
    ("", "valid_pass", False),            # 用户名为空
    ("valid_user", "", False),            # 密码为空
    ("invalid_user", "invalid_pass", False), # 无效凭证
]

@pytest.mark.parametrize("username,password,expected", test_data)
def test_user_login(username,password,expected):
    """数据驱动的用户登录测试"""
    # 模拟登录逻辑
    if username == "valid_user" and password == "valid_pass":
        login_result = True
    else:
        login_result = False

    assert login_result == expected

"""
进阶：从 JSON/Excel 读取数据
数据驱动核心价值：测试数据与测试逻辑分离，业务人员可直接维护 JSON/Excel 数据，无需改代码
"""