import pytest
import allure


@allure.feature("简单数学测试")
class TestMath:
    @allure.story("加法测试")
    def test_addition(self):
        """测试1+1是否等于2"""
        assert 1 + 1 == 2

    @allure.story("失败测试")
    def test_failure(self):
        """故意失败"""
        assert 6 == 456