from selenium.webdriver.common.by import By

class RatetaxiPageLocators:

    rate_type_list = By.XPATH, "//div[@class='tariff-cards']"
    rate_type = By.XPATH, "//div[@class='tcard']"
    rate_type_active = By.XPATH, "//div[@class='tcard active']"
    rate_type_title = By.XPATH, "//div[@class='tcard-title']"
    rate_i_discr = By.XPATH, "//button[@class[contains(.,'i-button tcard-i active')]]"
    rate_txt_discr = By.XPATH, "//div[@class='i-dPrefix']"

    order_info_phone = By.XPATH, "//div[@class='np-text']"
    order_pay_method = By.XPATH, "//div[@class='pp-text']"
    order_driver_comment = By.XPATH, "//label[text()='Комментарий водителю...']"
    order_requirements = By.XPATH, "//div[@class='reqs-head']"
    order_get_taxi = By.XPATH, "//span[@class='smart-button-main']"





