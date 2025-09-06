from selenium.webdriver.common.by import By


class GettaxiPageLocators:

    route_select_optimal = By.XPATH, "//div[text()='Оптимальный']"  # блок с выбором маршрута
    route_select_fast = By.XPATH, "//div[text()='Быстрый']"  # блок с выбором маршрута
    route_select_own = By.XPATH, "//div[text()='Свой']"  # блок с выбором маршрута

    route_active = By.XPATH, "//div[@class[contains(.,'mode active')]]"  # блок с выбором маршрута

    time_cast_text_area = By.XPATH, "//div[@class='results-text']"

    type_move = By.XPATH, "//div[@class='types-container']"

    button_get_taxi = By.XPATH, "//button[text()='Вызвать такси']"

    button_drive = By.XPATH, "//div[@class='type drive']"

    button_drive_rent = By.XPATH, "//button[text()='Забронировать']"

    move_type = By.XPATH, "//div[@class='type']"
    active_move_type = By.XPATH, "//div[@class='type active']"
    drive_move_type = By.XPATH, "//div[@class='type drive']"






