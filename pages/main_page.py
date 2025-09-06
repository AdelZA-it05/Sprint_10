import allure

from pages.base_page import BasePage
import data


class MainPage(BasePage):

    @allure.step('ввод разных адресов откуда/куда')
    def input_2_different_point(self):
        # точка откуда
        self.put_point_addres('from', data.POINT1_TEXT)
        # точка куда
        self.put_point_addres('to', data.POINT2_TEXT)

    @allure.step('ввод одинаковых адресов откуда/куда')
    def input_2_equal_point(self):
        # точка откуда
        self.put_point_addres('from', data.POINT1_TEXT)
        # точка куда
        self.put_point_addres('to', data.POINT1_TEXT)
