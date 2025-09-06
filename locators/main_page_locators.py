from selenium.webdriver.common.by import By

class MainPageLocators:
    main_page_text = By.XPATH, "//h1[text()='Войти на сайт']"  # текстна главной странице
    input_point_from = By.XPATH, "//input[@id='from']"  # адрес откуда
    input_point_to = By.XPATH, "//input[@id='to']"  # адрес куда

    ymap_point_from = By.XPATH, "//ymaps[text()='улица Хамовнический Вал, 34']" # точка откуда
    ymap_point_to = By.XPATH, "//ymaps[text()='Зубовский бульвар, 37']" # точка куда

    route_select = By.XPATH, "//div[text()='Оптимальный']"  # блок с выбором маршрута

    equal_route_text = By.XPATH, "//div[text()='Авто Бесплатно']"  # блок с текстом "Авто Бесплатно"
    equal_route_duration = By.XPATH, "//div[text()='В пути 0 мин.']"  # блок с текстом "В пути 0 мин"





