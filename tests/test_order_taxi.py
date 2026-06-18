import allure
from data import (
    adress_1,
    adress_2,
)
from pages.main_page import MainPage


class TestRoute:
    @allure.title(
        "5.1 Проверяет, что при выборе тарифа Рабочий, включаем чекбокс Столик для ноутбука, нажимаем кнопку Ввести номер и заказать - Появляется окно ожидания машины"
    )
    def test_сhecking_order_worker_tarif_with_laptop_option(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(adress_1)
            main_page.set_adress_to(adress_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
        with allure.step("Скролл к Требованиям"):
            main_page.scroll_to_reqs()
        with allure.step("Нажать кнопку Требования"):
            main_page.click_to_reqs()
        with allure.step("Скролл к тоглу Столик для ноутбука"):
            main_page.scroll_to_switcher()
        with allure.step("Нажать кнопку тогл"):
            main_page.click_switcher()
        with allure.step("Нажать кнопку Ввести номер и заказать"):
            main_page.click_to_order()
            assert main_page.get_waiting_window_displayed()

    @allure.title(
        "5.2 Проверяет, что после окончания таймера поиска машины - Отображается окно совершенного заказа"
    )
    def test_сhecking_waiting_window(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(adress_1)
            main_page.set_adress_to(adress_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
        with allure.step("Нажать кнопку Ввести номер и заказать"):
            main_page.click_to_order()
            assert main_page.get_order_number_displayed()

    @allure.title(
        "5.3 Проверяет, что при нажатии кнопки Детали в блоке Еще про поездку - Указана стоимость, которая была при выборе тарифа"
    )
    def test_сhecking_price(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(adress_1)
            main_page.set_adress_to(adress_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
            price_tarif = main_page.get_price_from_tarif()
        with allure.step("Нажать кнопку Ввести номер и заказать"):
            main_page.click_to_order()
            main_page.click_to_ditails()
            price_window = main_page.get_price_from_window()
            assert price_tarif == price_window

    @allure.title("5.4 Проверяет, что при нажатии кнопки Отмена - Окно закрывается")
    def test_сhecking_click_button_cansel(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(adress_1)
            main_page.set_adress_to(adress_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
        with allure.step("Нажать кнопку Ввести номер и заказать"):
            main_page.click_to_order()
            main_page.click_to_calcel()
            windows = main_page.get_close_window_displayed()
            assert not windows
