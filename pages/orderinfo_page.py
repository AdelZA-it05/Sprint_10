import allure

from pages.base_page import BasePage
from locators.order_info_locators import OrderinfoPageLocators


class OrderinfoPage(BasePage):

    @allure.step('заказать такси')
    def get_taxi(self):
        self.click_to_element_locator(OrderinfoPageLocators.rate_type_title)
        self.click_to_element_locator(OrderinfoPageLocators.note_table_check)
        self.click_to_element_locator(OrderinfoPageLocators.order_get_taxi)

    @allure.step('информация о заказе')
    def order_info(self):
        # блок заказ
        parent_order_element = self.find_element_with_wait(OrderinfoPageLocators.order_info)

        completed_order_text = self.get_text_from_element(OrderinfoPageLocators.n_min_arrive_car)
        car_num = self.get_text_from_element(OrderinfoPageLocators.number_car)
        car_image = parent_order_element.find_element(*OrderinfoPageLocators.image_car).get_attribute('src')[-3:]
        return completed_order_text, car_num, car_image

    @allure.step('информация о заказе')
    def driver_info(self):
        parent_driver_elements = self.find_elements_with_wait(OrderinfoPageLocators.driver_info)

        driver_name = parent_driver_elements[0].find_element(*OrderinfoPageLocators.driver_info_name).text
        driver_rating = self.get_text_from_element(OrderinfoPageLocators.driver_info_rating)
        driver_image = parent_driver_elements[0].find_element(*OrderinfoPageLocators.driver_info_img).get_attribute(
            'src')[-3:]
        return driver_name, driver_rating, driver_image

    @allure.step('кнопки детали и отменить')
    def buttons_info(self):
        form_buttons = self.find_elements_with_wait(OrderinfoPageLocators.form_order_cancel_details)
        btn_cancel_text = form_buttons[1].find_element(*OrderinfoPageLocators.btn_cancel).text
        btn_detail_text = form_buttons[2].find_element(*OrderinfoPageLocators.btn_details).text
        return btn_cancel_text, btn_detail_text

    @allure.step('цена до заказа такси')
    def cust_before_order(self):
        cast_before = self.find_elements_with_wait(OrderinfoPageLocators.order_before_cast)[0].text.split()
        return cast_before

    @allure.step('цена после заказа такси')
    def cust_after_order(self):
        parent_details_form = self.find_elements_with_wait(OrderinfoPageLocators.order_add_details)
        cast_after = parent_details_form[3].text.split()
        return cast_after
