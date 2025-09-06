from selenium.webdriver.common.by import By

class OrderinfoPageLocators:

    rate_type_title = By.XPATH, "//div[@class='tcard-title']"
    note_table_check = By.XPATH, "//span[@class[contains(.,'slider round')]]"
    order_get_taxi = By.XPATH, "//span[@class='smart-button-main']"
    wait_car_form = By.XPATH, "//div[@class='order-header-title']"


    completed_order_form = By.XPATH, "//div[@class='order-header-content']"

    order_info = By.XPATH, "//div[@class='order-header-content']"  # заголовок соверённого заказа

    driver_info = By.XPATH, "//div[@class='order-btn-group']" # блоки соверённого заказа


    # Окно совершенного заказа Такси:
    driver_info_name = By.XPATH, ".//div[2]" # блок с информацией о водителе: Имя

    n_min_arrive_car = By.XPATH, "//div[@class='order-header-title']" # окно совершенного заказа такси: заголовок: n мин. и приедет >
    number_car = By.XPATH, "//div[@class='number']" # окно совершенного заказа такси: номер автомобиля
    image_car = By.XPATH, ".//img"  # блок с информацией о водителе: фото

    driver_info_rating = By.XPATH, "//div[@class='order-btn-rating']"  # блок с информацией о водителе: рейтинг в правом верхнем углу фото

    driver_info_img_parent = By.XPATH, ".//div[0]" # Блок с информацией о водителе: Имя
    driver_info_img = By.XPATH, ".//img"  # блок с информацией о водителе: фото

    form_order_cancel_details = By.XPATH, "//div[@class='order-btn-group']" # блок с кнопками отменить и детали
    button_order_cancel_details = By.XPATH, "//button[@class='order-button']" # кнопки отменить и детали
    order_add_details = By.XPATH, "//div[@class='o-d-sh']" # детали по заказу

    order_before_cast = By.XPATH, "//div[@class='tcard-price']" # цена по тарифу до заказа

    main_page_text = By.XPATH, "//span[@class='logo-disclaimer']"

    btn_cancel = By.XPATH, ".//div[1]"
    btn_details = By.XPATH, ".//div[1]"

