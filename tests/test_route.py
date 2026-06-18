import allure
from data import (
    ADRESS_1,
    ADRESS_2,
)
from pages.main_page import MainPage


class TestRoute:
    @allure.title(
        "1. Проверяет, что при вводе двух разных адресов на карте отображаются две точки"
    )
    def test_two_different_addresses_show_two_points_on_map(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(ADRESS_1)
            main_page.set_adress_to(ADRESS_2)
        with allure.step("Подождать появления маршрута"):
            main_page.wait_points_from_on_map()
            main_page.wait_points_to_on_map()
            assert main_page.get_point_from_displayed()
            assert main_page.get_point_to_displayed()

    @allure.title(
        "2. Проверяет, что при вводе двух разных адресов появляется блок выбора маршрута"
    )
    def test_two_different_addresses_show_place_for_choose_route(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(ADRESS_1)
            main_page.set_adress_to(ADRESS_2)
        with allure.step("Подождать появления блока выбора маршрута"):
            main_page.wait_place_choose_route()
            assert main_page.get_place_choose_route_displayed()

    @allure.title(
        "Проверяет, что при вводе двух разных адресов появляется блок с текстом 'Авто Бесплатно В пути 0 мин.'"
    )
    def test_two_same_addresses_show_text(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить одинаково адреса"):
            main_page.set_adress_from(ADRESS_1)
            main_page.set_adress_to(ADRESS_1)
            free_auto = main_page.get_text_free_auto()
            time_0 = main_page.get_text_time_0()
            assert free_auto == "Авто Бесплатно"
            assert time_0 == "В пути 0 мин."
