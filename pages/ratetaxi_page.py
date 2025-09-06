import allure

from pages.base_page import BasePage
from locators.ratetaxi_page_locators import RatetaxiPageLocators
from selenium.webdriver import ActionChains


class RatetaxiPage(BasePage):

    @allure.step('количество типов тарифов')
    def calc_rate_types(self):
        lst_rate_types = []

        parent_element = self.find_element_with_wait(RatetaxiPageLocators.rate_type_list)

        elements = parent_element.find_elements(*RatetaxiPageLocators.rate_type_title)
        for i in range(len(elements)):
            lst_rate_types.append(str(elements[i].text))

        return sorted(lst_rate_types), len(self.find_elements_with_wait(RatetaxiPageLocators.rate_type_active)) == 1

    @allure.step('описание тарифов')
    def rate_type_discr(self, driver):
        lst_discr_rate = []

        parent_element = self.find_element_with_wait(RatetaxiPageLocators.rate_type_list)
        buttuns = parent_element.find_elements(*RatetaxiPageLocators.rate_type_title)
        discr_elements = parent_element.find_elements(*RatetaxiPageLocators.rate_i_discr)
        elements = parent_element.find_elements(*RatetaxiPageLocators.rate_type_title)

        for i in range(len(discr_elements)):
            self.click_to_element(buttuns[i])

            action = ActionChains(driver).move_to_element(discr_elements[i])
            action.perform()

            lst_discr_rate.append(
                elements[i].text + ' - ' + driver.find_elements(*RatetaxiPageLocators.rate_txt_discr)[i].get_attribute(
                    'textContent'))

        return lst_discr_rate

    @allure.step('всплывающее окно с описанием тарифа')
    def rate_type_fields(self):
        phone_number = self.get_text_from_element(RatetaxiPageLocators.order_info_phone)
        pay_method = self.get_text_from_element(RatetaxiPageLocators.order_pay_method)
        driver_comment = self.get_text_from_element(RatetaxiPageLocators.order_driver_comment)
        order_requirements = self.get_text_from_element(RatetaxiPageLocators.order_requirements)
        get_taxi = self.get_text_from_element(RatetaxiPageLocators.order_get_taxi)

        return phone_number, pay_method, driver_comment, order_requirements, get_taxi


