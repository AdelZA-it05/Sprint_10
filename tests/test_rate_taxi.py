import allure
import pytest

import data
from pages.ratetaxi_page import RatetaxiPage


class TestRateaxiPage():

    @allure.title('Заказ тарифа Такси. Ввести два разных предустановленных адреса в поля "Откуда" и "Куда", выбрать вид маршрута Быстрый, нажать кнопку Вызвать такси')

    @allure.description('Открывается форма заказа со всеми 6 тарифами по ТЗ, один из них активный')
    @allure.testcase('Тест-кейс из Sprint_10')
    def test_open_rate_form(self, driver, routfasttaxi):
        testopenform = RatetaxiPage(driver)

        lst_rate_types, cnt_active_type = testopenform.calc_rate_types()


        assert lst_rate_types == data.RATE_TYPE_LIST and cnt_active_type == 1

    @allure.description('При наведении на иконку i в правом верхнем углу каждого тарифа отображается всплывающее окно с описанием тарифа, описание тарифа соответствует ТЗ')
    @allure.testcase('Тест-кейс из Sprint_10')
    @pytest.mark.xfail(reason="Баг-001 Sprint_10")
    def test_rate_discr(self, driver, routfasttaxi):
        testratediscr = RatetaxiPage(driver)

        lst_discr_rate = testratediscr.rate_type_discr(driver)

        assert lst_discr_rate == data.RATE_DISCR_LIST

    @allure.description('При наведении на иконку i в правом верхнем углу каждого тарифа отображается всплывающее окно с описанием тарифа, описание тарифа соответствует ТЗ')
    @allure.testcase('Тест-кейс из Sprint_10')
    def test_order_info_fields(self, driver, routfasttaxi):
        testinfofields = RatetaxiPage(driver)

        phone_number, pay_method, driver_comment, order_requirements, get_taxi = testinfofields.rate_type_fields()

        assert phone_number == data.CUST_PHONE and pay_method == data.PAY_METHOD and driver_comment == data.DRIVER_COMMENT and order_requirements == data.ORDER_REQUIREMENTS and get_taxi == data.GET_TAXI


