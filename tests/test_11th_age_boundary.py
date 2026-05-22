import pytest

# 边界值分析：有效等价类（18-120）、无效等价类（<18, >120）
boundary_data = [
    (0, False, "age_zero"),
    (1, False, "age_one_minor"),
    (17, False, "age_seventeen_minor"),
    (18, True, "age_eighteen_exactly"),
    (19, True, "age_nineteen_adult"),
    (120, True, "age_max_valid"),
    (121, True, "age_over_max")
]

@pytest.mark.parametrize("age,expected,msg",boundary_data,ids=[d[2] for d in boundary_data])
def test_age_validation(age,expected,msg):
    """年龄边界测试"""
    if 18 <= age <=120:
        result = True
    else:
        result =  False

    assert result == expected, msg    # 失败时显示自定义消息
    """
    带msg：FAILED tests/test_11th_age_boundary.py::test_age_validation[age_over_max] - AssertionError: age_over_max
    （直接显示什么FAILED）
    不带msg：
    FAILED tests/test_11th_age_boundary.py::test_age_validation[age_over_max] - assert False == True
    （只知道FAILED，不知道什么原因/类型）
    """
"""技巧：用 ids 参数自定义测试用例名称，失败时一眼定位问题场景"""