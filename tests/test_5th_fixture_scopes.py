import pytest
import time

# ====== 1. function 作用域（默认）======
@pytest.fixture(scope="function")
def func_fixture():
    print("\n[func] 准备 function 级资源")
    yield "func_data"
    print("[func] 清理 function 级资源")

# ====== 2. class 作用域 ======
@pytest.fixture(scope="class")
def class_fixture():
    print("\n[class] 准备 class 级资源")
    yield "class_data"
    print("[class] 清理 class 级资源")

# ====== 3. module 作用域 ======
@pytest.fixture(scope="module")
def module_fixture():
    print("\n[module] 准备 module 级资源")
    yield "module_data"
    print("[module] 清理 module 级资源")

# ====== 4. session 作用域（整个测试会话）=====
@pytest.fixture(scope="session")
def session_fixture():
    print("\n[session] 准备 session 级资源（全局唯一）")
    yield "session_data"
    print("[session] 清理 session 级资源")



# ====== 测试用例 ======
# 注意：class 级 fixture 需配合 TestClass 使用
class TestWithClassFixture:

    def test_class_1(self, class_fixture, session_fixture):
        print(f"class_1: {class_fixture}, {session_fixture}")
        assert "class" in class_fixture

    def test_class_2(self, class_fixture):
        print(f"class_2: {class_fixture}")
        assert len(class_fixture) > 0

def test_one(func_fixture, module_fixture):
    print(f"test_one 使用: {func_fixture}, {module_fixture}")
    assert func_fixture == "func_data"

def test_two(func_fixture, class_fixture):
    print(f"test_two 使用: {func_fixture}, {class_fixture}")
    assert class_fixture == "class_data"

