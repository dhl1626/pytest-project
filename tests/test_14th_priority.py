# tests/test_priority.py
import pytest

@pytest.mark.high
def test_checkout_flow():
    """下单流程（P0）"""
    assert True

@pytest.mark.medium
def test_coupon_apply():
    """优惠券功能（P1）"""
    assert True

@pytest.mark.low
def test_404_page():
    """404页面（P2）"""
    assert True