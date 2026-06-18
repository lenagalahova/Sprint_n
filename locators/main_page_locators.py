from selenium.webdriver.common.by import By


class MainLocators:
    input_from = (
        By.XPATH,
        './/input[@id = "from"]',
    )
    input_to = (
        By.XPATH,
        './/input[@id = "to"]',
    )
    point_from = (
        By.XPATH,
        './/ymaps[@class = "ymaps-2-1-79-placemark-overlay ymaps-2-1-79-user-selection-none"]',
    )
    point_to = (
        By.XPATH,
        '(//ymaps[contains(@class, "ymaps-2-1-79-placemark-overlay")])[2]',
    )

    place_choose_route = (
        By.XPATH,
        './/div[@class="type-picker shown"]',
    )
    text_free_auto = (
        By.XPATH,
        './/div[@class="results-text"]/div[@class="text" and text()="Авто Бесплатно"]',
    )
    text_time_0 = (
        By.XPATH,
        './/div[@class="results-text"]/div[@class="duration" and text()="В пути 0 мин."]',
    )
    active_tab = (
        By.XPATH,
        './/div[@class="modes-container"]//div[contains(@class, "mode active")]'
    )
    mode_of_route_оptimal = (
        By.XPATH,
        './/div[text()="Оптимальный"]',
    )
    mode_of_route_fast = (
        By.XPATH,
        './/div[text()="Быстрый"]',
    )
    mode_of_route_my = (
        By.XPATH,
        './/div[text()="Свой"]',
    )
    text_price_of_route = (By.XPATH, './/div[@class="results-text"]/div[@class="text"]')
    text_time_of_route = (
        By.XPATH,
        './/div[@class="results-text"]/div[@class="duration"]',
    )
    button_car = (
        By.XPATH,
        "//div[contains(@class, 'type') and .//img[contains(@src, 'car')]]",
    )
    button_walk = (
        By.XPATH,
        "//div[contains(@class, 'type') and .//img[contains(@src, 'walk')]]",
    )
    button_taxi = (
        By.XPATH,
        "//div[contains(@class, 'type') and .//img[contains(@src, 'taxi')]]",
    )
    button_bike = (
        By.XPATH,
        "//div[contains(@class, 'type') and .//img[contains(@src, 'bike')]]",
    )
    button_scooter = (
        By.XPATH,
        "//div[contains(@class, 'type') and .//img[contains(@src, 'scooter')]]",
    )
    button_drive = (
        By.XPATH,
        './/div[@class = "type drive"]',
    )
    button_call_taxi = (
        By.XPATH,
        './/button[@class = "button round" and text()="Вызвать такси"]',
    )
    button_booking = (
        By.XPATH,
        './/button[@class = "button round" and text()="Забронировать"]',
    )
    block_tarif_card = (By.XPATH, './/div[@class = "tariff-cards"]')
    # Тарифы такси
    active_tarif_card = (By.XPATH, './/div[@class = "tcard active"]')
    # Рабочий
    worker_tarif_card = (
        By.XPATH,
        './/div[@class="tcard-title" and text()= "Рабочий"]/parent::div',
    )
    worker_tarif_card_description = (
        By.XPATH,
        './/div[@class="i-dPrefix" and text()= "Для деловых особ, которых отвлекают"]/parent::div',
    )
    tarif_card_price = (
        By.XPATH,
        './/div[@class = "tcard active"]//div[@class="tcard-price"]',
    )
    # Сонный
    sleepy_tarif_card = (
        By.XPATH,
        './/div[@class="tcard-title" and text()= "Сонный"]/parent::div',
    )
    sleepy_tarif_card_description = (
        By.XPATH,
        './/div[@class="i-dPrefix" and text()= "Если мысли не выходят из головы"]/parent::div',
    )
    # Отпускной
    weekendly_tarif_card = (
        By.XPATH,
        './/div[@class="tcard-title" and text()= "Отпускной"]/parent::div',
    )
    weekendly_tarif_card_description = (
        By.XPATH,
        './/div[@class="i-dPrefix" and text()= "Если пришла пора отдохнуть"]/parent::div',
    )
    # Разговорчивый
    talkative_tarif_card = (
        By.XPATH,
        './/div[@class="tcard-title" and text()= "Разговорчивый"]/parent::div',
    )
    talkative_tarif_card_description = (
        By.XPATH,
        './/div[@class="i-dPrefix" and text()= "Для тех, кто не выспался"]/parent::div',
    )
    # Утешительный
    comforting_tarif_card = (
        By.XPATH,
        './/div[@class="tcard-title" and text()= "Утешительный"]/parent::div',
    )
    comforting_tarif_card_description = (
        By.XPATH,
        './/div[@class="i-dPrefix" and text()= "Если хочется свернуться калачиком"]/parent::div',
    )
    # Глянцевый
    glossy_tarif_card = (
        By.XPATH,
        './/div[@class="tcard-title" and text()= "Глянцевый"]/parent::div',
    )
    glossy_tarif_card_description = (
        By.XPATH,
        './/div[@class="i-dPrefix" and text()= "Если нужно блистать"]/parent::div',
    )
    # инфо о тарифах
    i_button_tarif_card = (
        By.XPATH,
        './/div[contains(@class, "tcard active")]//button[contains(@class, "tcard-i")]',
    )
    info_tarif_card = (
        By.XPATH,
        './/div[@class="tcard active"]//div[contains (@id, "tariff-card-")]',
    )
    text_title_info_tarif_card = (
        By.XPATH,
        './/div[@class="i-floating"]/div[@class="i-title"]',
    )
    text_info_tarif_card = (
        By.XPATH,
        './/div[@class="i-floating"]/div[@class="i-dPrefix"]',
    )
    # Блок под тарифами
    input_telephone = (
        By.XPATH,
        './/div[@class="np-button"]',
    )
    input_pay = (
        By.XPATH,
        './/div[@class="pp-button filled"]',
    )
    input_comment = (
        By.XPATH,
        './/input[@id="comment"]',
    )
    input_reqs = (
        By.XPATH,
        './/div[@class="reqs"]',
    )
    switcher_laptop_table = (
        By.XPATH,
        './/span[@class="slider round"]',
    )
    button_order = (
        By.XPATH,
        './/div[@class="smart-button-wrapper"]',
    )
    # заказ такси
    waiting_window = (
        By.XPATH,
        './/div[@class="order-body"]',
    )
    order_number = (
        By.XPATH,
        './/div[@class="order-number"]',
    )
    button_ditails = (
        By.XPATH,
        './/img[@alt="burger"]/parent::button[@class = "order-button"]',
    )
    info_text_price = (
        By.XPATH,
        './/div[@class = "o-d-sh" and text()= "Стоимость - "]',
    )
    button_cancel = (
        By.XPATH,
        '//img[@alt="close"]/parent::button[@class = "order-button"]',
    )
    # input_user_name = (
    #     By.XPATH,
    #     './/div[text()="Имя пользователя"]/following-sibling::input',
    # )
    # input_email = (
    #     By.XPATH,
    #     './/div[text()="Адрес электронной почты"]/following-sibling::input',
    # )
    # input_password = (
    #     By.XPATH,
    #     './/div[text()="Пароль"]/following-sibling::input',
    # )
    # button_create_upper = (
    #     By.XPATH,
    #     './/button[@class = "style_button__1FFWl styles_button__146Sy style_button_style_dark-blue__1cpq7 style_button_disabled__3OKp4"]',
    # )
    # button_create_down = (
    #     By.XPATH,
    #     './/button[@class = "style_button__1FFWl styles_button__146Sy style_button_style_dark-blue__1cpq7"]',
    # )
