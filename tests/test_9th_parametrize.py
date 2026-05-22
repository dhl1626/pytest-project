import pytest

# @pytest.mark.parametrize 装饰器
@pytest.mark.parametrize("input_val,expected",[
    (2,4),
    (-3,9),
    (0,0),
    (10,100)
])
def test_square(input_val,expected):
    """
    参数1："input_val,expected" → 测试函数的参数名（逗号分隔）
    参数2：[(2,4), (-3,9), ...] → 每组数据对应一次测试执行
    执行效果：pytest 会生成 4 个独立测试用例，失败时会明确显示哪组数据失败
    """
    assert input_val**2 == expected

# fixture 的参数化
@pytest.fixture(params=["chrome","firefox","edge"])
def browser(request):
    """
    params：传入参数列表
    request.param：获取当前参数值
    效果：每个使用 browser fixture 的测试函数，会自动执行 3 次（对应 3 个浏览器）
    """
    print(f"\n🚀 启动 {request.param} 浏览器")
    yield request.param
    print(f"\n🛑 关闭 {request.param} 浏览器")

def test_login(browser):
    """测试登录功能在不同浏览器下的表现"""
    print(f"  执行登录测试（浏览器：{browser}）")
    assert browser in ["chrome","firefox","edge"]   # 模拟登录成功

"""核心优势：测试逻辑只写 1 次，自动覆盖所有浏览器，代码复用率 100%"""