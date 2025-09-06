import allure

import data
from pages.gettaxi_page import GettaxiPage

from locators.gettaxi_page_locators import GettaxiPageLocators


class TestGettaxiPage():

    @allure.title('Подготовка к заказу такси. Ввести два разных предустановленных адреса в поля "Откуда" и "Куда"')

    @allure.description('При переключении между видами маршрута (Оптимальный\Быстрый) происходит смена активного таба и пересчет времени и стоимости маршрута')
    @allure.testcase('Тест-кейс из Sprint_10')
    def test_switch_route_type(self, driver, pointsrout):
        testswitchroutetype = GettaxiPage(driver)

        optimal_mode_text, optimal_text_area = testswitchroutetype.click_on_optimal()
        fast_mode_text, fast_text_area = testswitchroutetype.click_on_fast()

        # сравнение переменных
        assert optimal_mode_text != fast_mode_text and optimal_text_area != fast_text_area

    @allure.description('При переключении на вид маршрута Свой происходит смена активного таба и становятся активны типы передвижения (Машина, Пешком, Такси, Велосипед, Самокат, Драйв)')
    @allure.testcase('Тест-кейс из Sprint_10')
    def test_switch_own_type(self, driver, pointsrout):
        testswitchowntype = GettaxiPage(driver)

#       клик на свой
        own_mode_text = testswitchowntype.click_on_own()

        # подсчёт типов передвижения
        cnt_move_type = testswitchowntype.calc_route_types()

        # сравнение переменных
        assert own_mode_text == data.OWN_TYPE_TEXT and cnt_move_type == data.CNT_MOVE_TYPE

    @allure.description('При выборе вида маршрута Быстрый активна кнопка Вызвать такси')
    @allure.testcase('Тест-кейс из Sprint_10')
    def test_switch_fast_type(self, driver, pointsrout):
        testfastgettaxi = GettaxiPage(driver)

        # клик на быстрый
        testfastgettaxi.click_on_fast()

        # сравнение переменной
        assert testfastgettaxi.get_text_from_element(GettaxiPageLocators.button_get_taxi) == data.TEXT_TYPE_FAST

    @allure.description('При выборе вида маршрута Свой, типа передвижения Драйв активна кнопка Забронировать')
    @allure.testcase('Тест-кейс из Sprint_10')
    def test_switch_own_drive_type(self, driver, pointsrout):
        testswitchowntype = GettaxiPage(driver)

        # клик на свой
        testswitchowntype.click_on_own()

        # клик на драйв
        testswitchowntype.click_on_drive()

        assert testswitchowntype.find_element_with_wait_clickable(GettaxiPageLocators.button_drive_rent)
