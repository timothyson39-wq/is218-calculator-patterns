import pytest

from calculator.operations import Operations


@pytest.mark.parametrize(
    "operation,a,b,expected",
    [
        (Operations.subtract, 5, 3, 2),
        (Operations.subtract, -1.5, 2.25, -3.75),
        (Operations.subtract, 0, 0, 0),
        (Operations.multiply, 5, 3, 15),
        (Operations.multiply, -1.5, 2.5, -3.75),
        (Operations.multiply, 5, 0, 0),
        (Operations.divide, 6, 3, 2),
        (Operations.divide, 1.5, -2, -0.75),
        (Operations.divide, 0, 3, 0),
    ],
)
def test_arithmetic(operation, a, b, expected):
    assert operation(a, b) == pytest.approx(expected)


def test_divide_by_zero():
    with pytest.raises(ValueError, match="^Cannot divide by zero$"):
        Operations.divide(6, 0)
