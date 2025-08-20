import pytest
import allure


def error(msg):
    allure.step(f"{chr(0x274C)} error: {msg}")


@allure.feature("简单数学测试")
class TestMath:
    @allure.story("加法测试")
    @pytest.mark.加法测试
    def test_addition(self):
        """测试1+1是否等于2"""
        assert 1 + 1 == 2

    @allure.story("失败测试")
    @pytest.mark.失败测试
    def test_failure(self):
        """故意失败"""
        flag = 6 == 456
        if not flag:
            error("6不能等于456")
