import allure
from data import (
    adress_1,
    adress_2,
)
from pages.main_page import MainPage
# python3 -m pytest

class TestRoute:

    @allure.title(
        "3. Проверяет, что при переключении на Оптимальный маршрут происходит смена активного таба и пересчет времени и стоимости маршрута"
    )
    def test_switch_optimal(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(adress_1)
            main_page.set_adress_to(adress_2)
        with allure.step("Получить текст из блока о поездке"):
            price = main_page.get_text_price()
            time = main_page.get_text_time()
            fast_tab_text = main_page.get_active_tab_text()
        with allure.step("Переключение маршрута на Оптимальный"):
            main_page.click_to_optimal()
        with allure.step("Получить текст из блока о поездке"):
            price_2 = main_page.get_text_price()
            time_2 = main_page.get_text_time()
            optimal_tab_text = main_page.get_active_tab_text()
            assert price != price_2
            assert time != time_2
            assert optimal_tab_text != fast_tab_text

    @allure.title(
        "Проверяет, что при переключении на Быстрый маршрут происходит смена активного таба и пересчет времени и стоимости маршрута"
    )
    def test_switch_fast(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(adress_1)
            main_page.set_adress_to(adress_2)
        with allure.step("Переключение маршрута на Оптимальный"):
            main_page.click_to_optimal()
        with allure.step("Получить текст из блока о поездке"):
            price_2 = main_page.get_text_price()
            time_2 = main_page.get_text_time()
            optimal_tab_text = main_page.get_active_tab_text()
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Получить текст из блока о поездке"):
            price_3 = main_page.get_text_price()
            time_3 = main_page.get_text_time()
            fast_tab_text = main_page.get_active_tab_text()
            assert price_3 != price_2
            assert time_3 != time_2
            assert optimal_tab_text != fast_tab_text

    @allure.title(
        "Проверяет, что при переключении на вид маршрута Свой происходит смена активного таба и становятся активны типы передвижения"
    )
    def test_switch_to_my_route(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(adress_1)
            main_page.set_adress_to(adress_2)
        with allure.step("Переключение маршрута на Свой"):
            main_page.click_to_my()
            my_tab_text = main_page.get_active_tab_text()
            assert "Свой" in my_tab_text
            assert main_page.is_enable_button_route()

    @allure.title(
        "Проверяет, что при выборе вида маршрута Быстрый активна кнопка Вызвать такси"
    )
    def test_call_taxi_button_active_on_fast(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(adress_1)
            main_page.set_adress_to(adress_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
            assert main_page.get_button_call_taxi_displayed()

    @allure.title(
        "Проверяет, что при выборе вида маршрута Свой, типа передвижения Драйв активна кнопка Забронировать"
    )
    def test_book_button_active_on_my_with_drive(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(adress_1)
            main_page.set_adress_to(adress_2)
        with allure.step("Переключение маршрута на Свой"):
            main_page.click_to_my()
        with allure.step("Переключение на Драйв"):
            main_page.click_to_drive()
            assert main_page.get_button_booking_displayed()
