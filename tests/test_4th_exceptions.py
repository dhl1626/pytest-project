"""
什么是异常断言？
测试某个操作是否会抛出预期的异常，例如：
除零错误 ZeroDivisionError
索引越界 IndexError
类型错误 TypeError
自定义异常
"""
import pytest

# ========== 1. 基础异常断言 ==========
def test_divide_by_zero():
    """测试除零异常"""
    with pytest.raises(ZeroDivisionError):
        1 / 0

# ========== 2. 捕获异常对象（验证异常信息） ==========
def test_divide_by_zero_message():
    """捕获异常对象，验证异常消息"""
    with pytest.raises(ZeroDivisionError) as exc_info:
        1 / 0
    # 验证异常消息（可选）
    assert  "division by zero" in str(exc_info.value)

# ========== 3. 验证不会抛出异常（反向测试） ==========
def test_no_exception():
    """正常除法不应抛出异常"""
    with pytest.raises(ZeroDivisionError):
        10 / 2  # 这里不会抛出异常，测试会失败！

# ========== 4. 测试自定义异常 ==========
class CustomError(Exception):
    """自定义异常"""
    pass

def risky_function(x):
    if x < 0:
        raise CustomError("x 不能为负数")
    return x * 2

def test_custom_error():
    """测试自定义异常"""
    with pytest.raises(CustomError) as exc_info:
        risky_function(-1)
    print(exc_info.value)
    assert  "x 不能为负数" in str(exc_info.value)

# ========== 5. 测试多种异常（使用元组） ==========
def test_multiple_exceptions():
    """测试可能抛出多种异常的情况"""
    with pytest.raises((ValueError, TypeError)):
        int("abc")  # 会抛出 ValueError


# ========== 6. 验证异常的属性（进阶） ==========
def test_exception_attributes():
    """验证异常对象的属性"""

    class ValidationError(Exception):
        def __init__(self, field, message):
            self.field = field
            self.message = message
            super().__init__(f"{field}: {message}")

    def validate_age(age):
        if age < 0 or age > 150:
            raise ValidationError("age", "年龄必须在 0-150 之间")

    with pytest.raises(ValidationError) as exc_info:
        validate_age(200)

    # 验证异常对象的自定义属性
    assert exc_info.value.field == "age"
    assert "年龄必须在" in exc_info.value.message