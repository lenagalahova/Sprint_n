import allure
from locators.main_page_locators import MainLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = MainLocators

    @allure.step("Подождать появление страницы")
    def wait_visible_title(self):
        self.wait_visible(self.locators.title_signup)

    @allure.step("Ввести адрес От куда")
    def set_adress_from(self, adress_1):
        self.send_keys(self.locators.input_from, adress_1)

    @allure.step("Ввести адрес Куда")
    def set_adress_to(self, adress_2):
        self.send_keys(self.locators.input_to, adress_2)

    @allure.step("Подождать появления на карте точки А")
    def wait_points_from_on_map(self):
        self.wait_visible(self.locators.point_from)

    @allure.step("Подождать появления на карте точки Б")
    def wait_points_to_on_map(self):
        self.wait_visible(self.locators.point_to)

    @allure.step("Проверить видимость точки А")
    def get_point_from_displayed(self):
        try:
            return self.find_element(self.locators.point_to).is_displayed()
        except:
            return False

    @allure.step("Проверить видимость точки Б")
    def get_point_to_displayed(self):
        try:
            return self.find_element(self.locators.point_from).is_displayed()
        except:
            return False

    @allure.step("Подождать видимость блока выбора маршрута")
    def wait_place_choose_route(self):
        self.wait_visible(self.locators.place_choose_route)

    @allure.step("Проверить видимость блока выбора маршрута")
    def get_place_choose_route_displayed(self):
        try:
            return self.find_element(self.locators.place_choose_route).is_displayed()
        except:
            return False

    @allure.step("Получить текст из блока")
    def get_text_free_auto(self):
        return self.get_text(self.locators.text_free_auto)

    @allure.step("Получить текст из блока")
    def get_text_time_0(self):
        return self.get_text(self.locators.text_time_0)

    @allure.step("Тап на Оптимальный маршрут")
    def click_to_optimal(self):
        self.click(self.locators.mode_of_route_оptimal)

    @allure.step("Тап на Быстрый маршрут")
    def click_to_fast(self):
        self.click(self.locators.mode_of_route_fast)

    @allure.step("Тап на Свой маршрут")
    def click_to_my(self):
        self.click(self.locators.mode_of_route_my)

    @allure.step("Получить текст активного таба")
    def get_active_tab_text(self):
        return self.get_text(self.locators.active_tab)

    @allure.step("Получить текст из блока цена поездки")
    def get_text_price(self):
        return self.get_text(self.locators.text_price_of_route)

    @allure.step("Получить текст из блока время поездки")
    def get_text_time(self):
        return self.get_text(self.locators.text_time_of_route)

    @allure.step("Все ли кнопки доступны")
    def is_enable_button_route(self):
        for locator in [
            self.locators.button_bike,
            self.locators.button_car,
            self.locators.button_drive,
            self.locators.button_taxi,
            self.locators.button_walk,
            self.locators.button_scooter,
        ]:
            if not self.is_enable(locator):
                return False
        return True

    @allure.step("Проверить видимость кнопки Вызова такси")
    def get_button_call_taxi_displayed(self):
        try:
            return self.find_element(self.locators.button_call_taxi).is_displayed()
        except:
            return False

    @allure.step("Тап по кнопке драйв")
    def click_to_drive(self):
        self.click(self.locators.button_drive)

    @allure.step("Проверить видимость кнопки Забронировать")
    def get_button_booking_displayed(self):
        try:
            return self.find_element(self.locators.button_booking).is_displayed()
        except:
            return False

    @allure.step("Тап по кнопке Вызвать такси")
    def click_call_taxi(self):
        self.click(self.locators.button_call_taxi)

    @allure.step("Подождать появление блока тарифы")
    def wait_visible_tarif_card(self):
        self.wait_visible(self.locators.active_tarif_card)

    @allure.step("Проверить видимость активного блока тарифа")
    def get_tarif_card_displayed(self):
        try:
            return self.find_element(self.locators.active_tarif_card).is_displayed()
        except:
            return False

    @allure.step("Навести на кнопку i")
    def move_to_i_button(self):
        i_button = self.find_element(self.locators.i_button_tarif_card)
        self.move_to_element(i_button)


    @allure.step("Проверить видимость блока инфы о тарифе")
    def get_info_tarif_card_displayed(self):
        try:
            return self.find_element(self.locators.info_tarif_card).is_displayed()
        except:
            return False

    @allure.step("Получить текст заголовка из блока Рабочий")
    def get_title_text_worker(self):
        return self.get_text(self.locators.worker_tarif_card)

    @allure.step("Получить текст описания из блока Рабочий")
    def get_description_text_worker(self):
        return self.get_text(self.locators.worker_tarif_card_description)

    @allure.step("Тап по кнопке Сонный")
    def click_sleppy(self):
        self.click(self.locators.sleepy_tarif_card)

    @allure.step("Получить текст заголовка из блока Сонный")
    def get_title_text_sleepy(self):
        return self.get_text(self.locators.sleepy_tarif_card)

    @allure.step("Получить текст описания из блока Сонный")
    def get_description_text_sleppy(self):
        return self.get_text(self.locators.sleepy_tarif_card_description)

    @allure.step("Тап по кнопке Отпускной")
    def click_weekendly(self):
        self.click(self.locators.weekendly_tarif_card)

    @allure.step("Получить текст заголовка из блока Отпускной")
    def get_title_text_weekendly(self):
        return self.get_text(self.locators.weekendly_tarif_card)

    @allure.step("Получить текст описания из блока Отпускной")
    def get_description_text_weekendly(self):
        return self.get_text(self.locators.weekendly_tarif_card_description)

    @allure.step("Тап по кнопке Разговорчивый")
    def click_talkative(self):
        self.click(self.locators.talkative_tarif_card)

    @allure.step("Получить текст заголовка из блока Разговорчивый")
    def get_title_text_talkative(self):
        return self.get_text(self.locators.talkative_tarif_card)

    @allure.step("Получить текст описания из блока Разговорчивый")
    def get_description_text_talkative(self):
        return self.get_text(self.locators.talkative_tarif_card_description)

    @allure.step("Тап по кнопке Утешительный")
    def click_comforting(self):
        self.click(self.locators.comforting_tarif_card)

    @allure.step("Получить текст заголовка из блока Утешительный")
    def get_title_text_comforting(self):
        return self.get_text(self.locators.comforting_tarif_card)

    @allure.step("Получить текст описания из блока Утешительный")
    def get_description_text_comforting(self):
        return self.get_text(self.locators.comforting_tarif_card_description)

    @allure.step("Тап по кнопке Глянцевый")
    def click_glossy(self):
        self.click(self.locators.glossy_tarif_card)

    @allure.step("Получить текст заголовка из блока Глянцевый")
    def get_title_text_glossy(self):
        return self.get_text(self.locators.glossy_tarif_card)

    @allure.step("Получить текст описания из блока Глянцевый")
    def get_description_text_glossy(self):
        return self.get_text(self.locators.glossy_tarif_card_description)

    @allure.step("Скролл к требованиям")
    def scroll_to_reqs(self):
        self.scroll_to_element(self.locators.input_reqs)

    @allure.step("Нажать на Требования к заказу")
    def click_to_reqs(self):
        self.click(self.locators.input_reqs)

    @allure.step("Все ли поля отображжаются")
    def is_enable_place_for_order(self):
        for locator in [
            self.locators.input_comment,
            self.locators.input_pay,
            self.locators.input_telephone,
            self.locators.input_reqs,
            self.locators.button_order,
        ]:
            if not self.is_enable(locator):
                return False
        return True
    

    @allure.step("Скролл к тоглу")
    def scroll_to_switcher(self):
        self.scroll_to_element(self.locators.switcher_laptop_table)

    @allure.step("Переключить тогл")
    def click_switcher(self):
        self.click(self.locators.switcher_laptop_table)

    @allure.step("Нажать на кнопку Ввести номер и заказать")
    def click_to_order(self):
        self.click(self.locators.button_order)

    @allure.step("Проверить видимость окна ожидания")
    def get_waiting_window_displayed(self):
        try:
            return self.find_element(self.locators.waiting_window).is_displayed()
        except:
            return False
        
    @allure.step("Подождать окончания таймера")
    def waiting_timer(self):
        self.wait_visible(self.locators.order_number)

    @allure.step("Проверить видимость номера заказа")
    def get_order_number_displayed(self):
        try:
            return self.find_element(self.locators.order_number).is_displayed()
        except:
            return False
        
    
    @allure.step("Получить цену активного тарифа")
    def get_price_from_tarif(self):
        price_text = self.get_text(self.locators.tarif_card_price)
        price_number = ''.join(filter(str.isdigit, price_text))
        return int(price_number)

    @allure.step("Получить цену из деталей в окне заказа")
    def get_price_from_window(self):
        price_text = self.get_text(self.locators.info_text_price)
        price_number = ''.join(filter(str.isdigit, price_text))
        return int(price_number)

    @allure.step("Нажать на кнопку Детали")
    def click_to_ditails(self):
        self.click(self.locators.button_ditails)
        
    @allure.step("Нажать на кнопку Отмена")
    def click_to_calcel(self):
        self.click(self.locators.button_cancel)

    @allure.step("Проверить закрытие окна ожидания")
    def get_close_window_displayed(self):
        try:
            return self.find_element(self.locators.waiting_window).is_displayed()
        except:
            return False