import allure
import pytest

import data
from pages.orderinfo_page import OrderinfoPage

from locators.order_info_locators import OrderinfoPageLocators


class TestRateaxiPage():

    @allure.title('Сценарий. Ввести два разных предустановленных адреса в поля "Откуда" и "Куда", выбрать вид маршрута Быстрый, нажать кнопку Вызвать такси')

    @allure.description('Выбираем тариф Рабочий, включаем чекбокс Столик для ноутбука, нажимаем кнопку Ввести номер и заказать - Появляется окно ожидания машины (проверить элементы по ТЗ)')
    @allure.testcase('Тест-кейс из Sprint_10')
    @pytest.mark.xfail(reason="Баг-002 Sprint_10")
    def test_wait_car(self, driver, routfasttaxi):
        testwaitcar = OrderinfoPage(driver)

        testwaitcar.get_taxi()

        assert testwaitcar.get_text_from_element(OrderinfoPageLocators.wait_car_form) == data.WAIT_CAR_TEXT

    @allure.description('Дождаться окончания таймера поиска машины - Отображается окно совершенного заказа (проверить элементы по ТЗ)')
    @allure.testcase('Тест-кейс из Sprint_10')
    def test_car_discr(self, driver, workrategettaxi):
        testсompletedorder = OrderinfoPage(driver)

        testсompletedorder.wait_to_element(OrderinfoPageLocators.driver_info_rating)

        # блок заказ
        completed_order_text, car_num, car_image = testсompletedorder.order_info()


        # блок информайия о водителе
        driver_name, driver_rating, driver_image = testсompletedorder.driver_info()

        # блок кнопки
        btn_cancel, btn_detail = testсompletedorder.buttons_info()

        assert data.COMPLETED_ORDER_TEXT in completed_order_text and car_image == data.COMPLETED_ORDER_IMG and driver_image == data.COMPLETED_ORDER_DRIVER_IMG and btn_cancel == data.COMPLETED_ORDER_BTN_CANCEL and btn_detail == data.COMPLETED_ORDER_BTN_DETAILS and isinstance(car_num[0], str) and isinstance(car_num[2], str)


    @allure.description('Нажать кнопку Детали в блоке Еще про поездку - Указана стоимость, которая была при выборе тарифа')
    @allure.testcase('Тест-кейс из Sprint_10')
    def test_order_cast(self, driver, workrategettaxi):
        testordercast = OrderinfoPage(driver)

        cast_before = testordercast.cust_before_order()

        # ожидание формы совершённого заказа
        testordercast.wait_to_element(OrderinfoPageLocators.driver_info_rating)

        # клик детали
        parent_buttons = testordercast.find_elements_with_wait(OrderinfoPageLocators.button_order_cancel_details)
        testordercast.click_to_element(parent_buttons[1])

        cust_after = testordercast.cust_after_order()

        assert cast_before[0]+cast_before[1] == cust_after[2]

    @allure.description('Нажать кнопку Отмена - Окно закрывается')
    @allure.testcase('Тест-кейс из Sprint_10')
    @pytest.mark.xfail(reason="Баг-002 Sprint_10")
    def test_button_cancel(self, driver, workrategettaxi):
        testordercast = OrderinfoPage(driver)

        testordercast.wait_to_element(OrderinfoPageLocators.driver_info_rating)
        # кнопки: отменить и детали
        parent_buttons = testordercast.find_elements_with_wait(OrderinfoPageLocators.button_order_cancel_details)
        testordercast.click_to_element(parent_buttons[0])

        assert testordercast.wait_close_element(OrderinfoPageLocators.n_min_arrive_car)

