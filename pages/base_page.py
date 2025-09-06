from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from faker import Faker
fake = Faker()
import allure

import data
from locators.main_page_locators import MainPageLocators


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 45
        self.wait = WebDriverWait(self.driver, self.timeout)

    @allure.step('переход по url')
    def go_to_url(self, url):
        self.driver.get(url)


    @allure.step('поиск элемента с ожиданием')
    def wait_close_element(self, locator):
        self.wait.until(expected_conditions.invisibility_of_element_located(locator))

    @allure.step('поиск элемента с ожиданием')
    def find_element_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step('поиск элемента с ожиданием кликабельности')
    def find_element_with_wait_clickable(self, locator):
        self.wait.until(expected_conditions.element_to_be_clickable(locator))
        return self.driver.find_element(*locator)

    def find_elements_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_elements(*locator)

    @allure.step('клик по элемент локатора')
    def click_to_element_locator(self, locator):
            WebDriverWait(self.driver, self.timeout).until(expected_conditions.element_to_be_clickable(locator))
            self.driver.find_element(*locator).click()

    @allure.step('клик по локатору кнопки для Firefox')
    def click_on_element_for_firefox(self, locator):
        element = self.find_element_with_wait(locator)
        ActionChains(self.driver).move_to_element(element).click().perform()



    @allure.step('клик по web-элементу')
    def click_to_element(self, element):
        WebDriverWait(self.driver, self.timeout).until(expected_conditions.element_to_be_clickable(element))
        element.click()


    @allure.step('клик по web-элементу кнопки для Firefox')
    def click_on_web_element_for_firefox(self, element):
        ActionChains(self.driver).move_to_element(element).click().perform()

    @allure.step('добавление текста на элемент')
    def add_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    @allure.step('добавление текста на web-элемент')
    def add_text_to_web_element(self, web_element, text):
        web_element.send_keys(text)

    @allure.step('получение текста элемента')
    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text

    @allure.step('получение текущего url')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('ожидание видимости элемента')
    def wait_to_element(self, element_locator):
        self.wait.until(expected_conditions.visibility_of_element_located(element_locator))

    @allure.step('ожидание кликабельности элемента')
    def wait_element_to_clickable(self, element_locator):
        self.wait.until(expected_conditions.element_to_be_clickable(element_locator))

    @allure.step('ожидание элемента по условию')
    def wait_until_condition(self, element_locator, expected_text, is_param):
        if is_param == 0:
            self.wait_to_element(element_locator, expected_text)
            self.wait.until(
                expected_conditions.text_to_be_present_in_element(element_locator, expected_text)
            )
        else:
            self.wait.until_not(
                expected_conditions.text_to_be_present_in_element(element_locator, expected_text)
            )

    @allure.step('прокрутка элемента')
    def scroll_try_to_element(self, locator):
        """Пролистать страницу до элемента"""
        element = self.find_element_with_wait(locator)
        try:
            actions = ActionChains(self.driver)
            actions.move_to_element(element).perform()
        except:
            self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('прокрутка web-элемента')
    def scroll_try_to_web_element(self, element):
        """Пролистать страницу до элемента"""
        try:
            actions = ActionChains(self.driver)
            actions.move_to_element(element).perform()
        except:
            self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('перетаскивание элемента')
    def drag_and_drop_element(self, locator_from, locator_to):
        WebDriverWait(self.driver, 25).until(expected_conditions.visibility_of_element_located(locator_from))
        WebDriverWait(self.driver, 25).until(expected_conditions.visibility_of_element_located(locator_to))
        element_from = self.driver.find_element(*locator_from)
        element_to = self.driver.find_element(*locator_to)
        self.driver.execute_script("""
           var source = arguments[0];
           var target = arguments[1];
           var evt = document.createEvent("DragEvent");
           evt.initMouseEvent("dragstart", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
           source.dispatchEvent(evt);
           evt = document.createEvent("DragEvent");
           evt.initMouseEvent("dragenter", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
           target.dispatchEvent(evt);
           evt = document.createEvent("DragEvent");
           evt.initMouseEvent("dragover", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
           target.dispatchEvent(evt);
           evt = document.createEvent("DragEvent");
           evt.initMouseEvent("drop", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
           target.dispatchEvent(evt);
           evt = document.createEvent("DragEvent");
           evt.initMouseEvent("dragend", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
           source.dispatchEvent(evt);
        """, element_from, element_to)

    @allure.step('ввод адреса откуда/куда')
    def put_point_addres(self, par_from_to, par_addres):
        if par_from_to == 'from':
            self.find_element_with_wait(MainPageLocators.input_point_from)
            self.add_text_to_element(MainPageLocators.input_point_from, par_addres)
        elif par_from_to == 'to':
            self.find_element_with_wait(MainPageLocators.input_point_to)
            self.add_text_to_element(MainPageLocators.input_point_to, par_addres)

