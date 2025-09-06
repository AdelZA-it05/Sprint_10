import allure

from pages.base_page import BasePage
from locators.gettaxi_page_locators import GettaxiPageLocators
import data


class GettaxiPage(BasePage):

    @allure.step('клик на оптимальный, возврат времени и стоимости продукта')
    def click_on_optimal(self):
        self.click_to_element_locator(GettaxiPageLocators.route_select_optimal)
        return self.get_text_from_element(GettaxiPageLocators.route_active), self.get_text_from_element(GettaxiPageLocators.time_cast_text_area).split()

    @allure.step('клик на быстрый возврат времени и стоимости продукта')
    def click_on_fast(self):
        # клик на быстрый
        self.click_to_element_locator(GettaxiPageLocators.route_select_fast)
        return self.get_text_from_element(GettaxiPageLocators.route_active), self.get_text_from_element(GettaxiPageLocators.time_cast_text_area).split()

    @allure.step('клик на свой')
    def click_on_own(self):
        # клик на свой
        self.click_to_element_locator(GettaxiPageLocators.route_select_own)
        return self.get_text_from_element(GettaxiPageLocators.route_active)

    @allure.step('клик на драйв')
    def click_on_drive(self):
        # клик на драйв
        self.click_to_element_locator(GettaxiPageLocators.button_drive)


    @allure.step('подсчёт типов передвижения')
    def calc_route_types(self):
        parent_element = self.find_element_with_wait(GettaxiPageLocators.type_move)
        cnt_move_type = len(parent_element.find_elements(*GettaxiPageLocators.move_type))
        cnt_move_type += len(parent_element.find_elements(*GettaxiPageLocators.active_move_type))
        cnt_move_type += len(parent_element.find_elements(*GettaxiPageLocators.drive_move_type))
        return cnt_move_type