import pytest

# @pytest.mark.skip
@pytest.mark.skip(reason = "i will not included in this build")


def test_demo_1():
    assert True

def test_demo_2():
    assert True

def test_demo_3():
    assert True

