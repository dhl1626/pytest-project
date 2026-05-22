import pytest
import math

class Test_Math:
    def test_multiply(self):
        assert 4 * 5 == 20

    def test_divide(self):
        import pytest
        with pytest.raises(ZeroDivisionError):
            assert 1 / 0

    @pytest.mark.parametrize("x", list(range(1, 1001)))
    def test_sqrt(self,x):
        """计算1000次平方根——串行慢，并行快"""
        result = math.sqrt(x)
        assert result > 0