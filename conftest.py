# conftest.py
import pytest
import os
import shutil
import time
from datetime import datetime
"""
conftest.py 文件中定义的 fixture 会被自动加载，无需在测试文件中导入
"""
@pytest.fixture(scope="session")
def project_root():
    """返回项目根路径"""
    return os.path.dirname(os.path.abspath(__file__))

@pytest.fixture(scope="module")
def temp_dir(project_root):
    """为每个测试模块创建临时目录"""
    import tempfile
    dir_path = tempfile.mkdtemp(prefix="test_", dir=project_root)
    print(f"\n[module] 创建临时目录: {dir_path}")
    yield dir_path
    print(f"[module] 删除临时目录: {dir_path}")
    shutil.rmtree(dir_path)     # 可以删除整个目录树，包括所有文件和子目录
    # os.rmdir(dir_path)        # 只能删除空目录，如果目录中有文件或子目录会报错

@pytest.fixture
def mock_user():
    """每个测试函数的模拟用户"""
    return {"id": 1001, "name": "TestUser", "role": "tester"}

# 效果：pytest 会先执行 high，再 medium，最后 low，无需手动调整测试函数顺序
def pytest_collection_modifyitems(config, items):
    """根据 mark 优先级重排测试顺序：high > medium > low"""
    priority_order = {"high": 0, "medium": 1, "low": 2}

    def get_priority(item):
        for mark in item.own_markers:
            if mark.name in priority_order:
                return priority_order[mark.name]
        return 3  # 默认最低优先级

    items.sort(key=lambda x: get_priority(x))

# _start_time = None

# def pytest_sessionstart(session):
#     global _start_time
#     _start_time = time.time()
#     print(f"\n⏱️  开始测试：{datetime.now().strftime('%H:%M:%S')}")

# def pytest_sessionfinish(session, exitstatus):
#     duration = time.time() - _start_time
#     print(f"\n✅ 测试完成！总耗时: {duration:.2f} 秒")
#     if session.testscollected > 0:
#         print(f"📊 平均每测试用例: {duration / session.testscollected:.2f}s")
#     else:
#         print("📊 没有执行任何测试用例")


def pytest_configure(config):
    """在 pytest 配置阶段执行（最早期的钩子之一）"""
    print("\n🔧 [pytest_configure] 正在初始化测试环境...")

    # 检查必需的环境变量
    required_vars = ["API_KEY", "DB_HOST"]
    missing_vars = [var for var in required_vars if not os.getenv(var)]

    if missing_vars:
        pytest.exit(f"❌ 缺少必要环境变量: {', '.join(missing_vars)}", 1)

    print("✅ 所有环境变量已就绪")


def pytest_sessionstart(session):
    """在测试会话开始时执行（所有测试运行前）"""
    print(f"\n🚀 [pytest_sessionstart] 开始执行 {session.config.option.keyword or '全部'} 测试")


# 自定义测试报告
from datetime import datetime

_test_results = []

def pytest_runtest_logreport(report):
    """每次测试执行后调用（包括 setup/call/teardown 阶段）"""
    if report.when == "call":  # 只关注测试执行阶段
        _test_results.append({
            "nodeid": report.nodeid,
            "outcome": report.outcome,
            "duration": f"{report.duration:.2f}s",
            "message": str(report.longrepr) if report.failed else ""
        })


def pytest_sessionfinish(session, exitstatus):
    """测试会话结束时执行（所有测试完成后）"""
    print("\n" + "=" * 60)
    print("📊 自定义测试报告摘要")
    print("=" * 60)

    passed = len([r for r in _test_results if r["outcome"] == "passed"])
    failed = len([r for r in _test_results if r["outcome"] == "failed"])
    skipped = len([r for r in _test_results if r["outcome"] == "skipped"])

    print(f"总用例数: {len(_test_results)}")
    print(f"通过: {passed} | 失败: {failed} | 跳过: {skipped}")
    print(f"执行时间: {sum(float(r['duration'][:-1]) for r in _test_results):.2f}s")

    if failed > 0:
        print("\n🔥 失败用例详情:")
        for r in _test_results:
            if r["outcome"] == "failed":
                print(f"  ❌ {r['nodeid']} ({r['duration']})")
                if r["message"]:
                    # 提取关键错误行
                    error_lines = r['message'].split('\n')
                    if len(error_lines) >= 2:
                        key_error_line = error_lines[-2]
                    else:
                        key_error_line = error_lines[0] if error_lines else ""
                    print(f"     错误: {key_error_line}")

    print("=" * 60)