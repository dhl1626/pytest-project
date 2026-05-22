import pytest

# ========== 1. 基础断言（智能显示失败详情） ==========
def test_basic_assert():
    """基础断言 - 失败时会显示 a 和 b 的值"""
    a = 5
    b = 3
    assert a+b == 10    # 故意写错，观察pytest的智能提示

# ========== 2. 列表/字典断言 ==========
def test_dict_assert():
    """字典断言 - 失败时显示缺失/多余/错误的键值"""
    user = {"name": "张三","age": 25,"city": "上海"}
    assert user["name"] == "李四"     # 故意写错

# ========== 3. 字符串断言 ==========
def test_string_assert():
    """字符串断言 - 支持 in、startswith、endswith"""
    text = "Hello, World! Welcome to pytest"
    assert "python" in text       # 故意写错
    assert text.startswith("Hi")    # 故意写错

# ========== 4. 浮点数断言（注意精度问题） ==========
def test_float_assert():
    """浮点数断言 - 建议用 pytest.approx()"""
    result = 0.1 + 0.2
    assert result == 0.3    # 可能失败！浮点精度问题
    # 正确写法：使用 pytest.approx()
    # assert result == pytest.approx(0.3)

# ========== 5. 空值/布尔值断言 ==========
def test_none_assert():
    """None 断言"""
    value = None
    assert value is not None  # 故意写错

def test_boolean_assert():
    """布尔值断言"""
    is_valid = True
    assert not is_valid  # 故意写错