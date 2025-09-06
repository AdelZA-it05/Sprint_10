from selenium import webdriver
import pytest

import data
from pages.main_page import MainPage
from locators.gettaxi_page_locators import GettaxiPageLocators
from locators.order_info_locators import OrderinfoPageLocators


@pytest.fixture()
def driver():
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options)
    yield driver
    driver.quit()


@pytest.fixture()
def pointsrout(driver):
    driver.get(data.BASE_URL)
    # точка откуда
    MainPage(driver).put_point_addres('from', data.POINT1_TEXT)
    # точка куда
    MainPage(driver).put_point_addres('to', data.POINT2_TEXT)
    return pointsrout

@pytest.fixture()
def routfasttaxi(driver, pointsrout):
    # клик на быстрый
    MainPage(driver).click_to_element_locator(GettaxiPageLocators.route_select_fast)
    # клик вызвать такси
    MainPage(driver).click_to_element_locator(GettaxiPageLocators.button_get_taxi)
    return routfasttaxi

@pytest.fixture()
def routfasttaxi(driver, pointsrout):
    # клик на быстрый
    MainPage(driver).click_to_element_locator(GettaxiPageLocators.route_select_fast)
    # клик вызвать такси
    MainPage(driver).click_to_element_locator(GettaxiPageLocators.button_get_taxi)
    return routfasttaxi

@pytest.fixture()
def workrategettaxi(driver, pointsrout, routfasttaxi):
    # клик на выбор тарифа
    MainPage(driver).click_to_element_locator(OrderinfoPageLocators.rate_type_title)
    # клик заказать такси
    MainPage(driver).click_to_element_locator(OrderinfoPageLocators.order_get_taxi)
    return workrategettaxi
