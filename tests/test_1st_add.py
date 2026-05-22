def test_add():
    """测试加法"""
    assert 2+3 ==5

def test_string_concat():
    """测试字符串拼接"""
    assert "hello" + "world" == "helloworld"

def test_list_length():
    """测试列表长度"""
    my_list = [1,2,3]
    assert len(my_list) == 3
    assert len(my_list) != 5
