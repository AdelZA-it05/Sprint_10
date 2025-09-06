import allure

import data
from pages.main_page import MainPage

from locators.main_page_locators import MainPageLocators


class TestSelectroutrPage():

    # главная страница
    @allure.title('Отрисовка маршрута')

    @allure.description('При вводе двух разных предустановленных адресов в поля "Откуда" и "Куда" на карте отображаются две точки начала и конца маршрута')
    @allure.testcase('Тест-кейс из Sprint_10')
    def test_point_2_point(self, driver):
        test2point = MainPage(driver)
        test2point.go_to_url(data.BASE_URL)

        test2point.input_2_different_point()

        # проверка соответствия введённым значениям
        assert data.POINT1_TEXT.lower() in test2point.get_text_from_element(MainPageLocators.ymap_point_from).lower() and data.POINT2_TEXT.lower() in test2point.get_text_from_element(MainPageLocators.ymap_point_to).lower()


    # главная страница
    @allure.title('Отрисовка блока с выбором маршрута')

    @allure.description('При вводе двух разных предустановленных адресов в поля "Откуда" и "Куда" под выбором адресов отображается блок с выбором маршрута')
    @allure.testcase('Тест-кейс из Sprint_10')
    def test_route_different_addres(self, driver):
        testdifferentpoint = MainPage(driver)
        testdifferentpoint.go_to_url(data.BASE_URL)

        testdifferentpoint.input_2_different_point()

        assert testdifferentpoint.get_text_from_element(MainPageLocators.route_select) == data.ROUTE_SELECT_TEXT

    @allure.description('При вводе одинакового адреса в поля "Откуда" и "Куда" под выбором адресов отображается блок с выбором маршрута с текстом "Авто Бесплатно В пути 0 мин."')
    @allure.testcase('Тест-кейс из Sprint_10')
    def test_route_equal_addres(self, driver):
        testequalpoint = MainPage(driver)
        testequalpoint.go_to_url(data.BASE_URL)

        testequalpoint.input_2_equal_point()

        assert testequalpoint.get_text_from_element(MainPageLocators.equal_route_text) == data.EQUAL_ROUTE_TEXT and testequalpoint.get_text_from_element(MainPageLocators.equal_route_duration) == data.EQUAL_ROUTE_DURATION

