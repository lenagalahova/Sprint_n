import allure
import pytest
from data import (
    ADRESS_1,
    ADRESS_2,
    TITLE_WORKER,
    WORKER_DESCRIPTION,
    TITLE_SLEEPY,
    SLEEPY_DESCRIPTION,
    TITLE_WEEKENDLY,
    WEEKENDLY_DESCRIPTION,
    TITLE_TALKATIVE,
    TALKATIVE_DESCRIPTION,
    TITLE_COMFORTING,
    COMFORTING_DESCRIPTION,
    TITLE_GLOSSY,
    GLOSSY_DESCRIPTION,
)
from pages.main_page import MainPage


class TestRoute:
    @allure.title(
        "4.1 Проверяет, что при выборе вида маршрута Быстрый, нажатии кнопки Вызвать такси, Открывается форма заказа со всеми 6 тарифами по ТЗ, один из них активный"
    )
    def test_open_form_order_then_click_call_taxi(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(ADRESS_1)
            main_page.set_adress_to(ADRESS_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
            main_page.wait_visible_tarif_card()
            assert main_page.get_tarif_card_displayed()

    @allure.title(
        "4.2 Проверяет, что при  наведении на иконку i в правом верхнем углу Рабочего тарифа отображается всплывающее окно с описанием тарифа, описание тарифа соответствует ТЗ"
    )
    def test_open_description_form_then_click_i_button(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(ADRESS_1)
            main_page.set_adress_to(ADRESS_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
            main_page.move_to_i_button()
            title = main_page.get_title_text_worker()
            desc = main_page.get_description_text_worker()
            assert main_page.get_info_tarif_card_displayed()
            assert TITLE_WORKER in title
            assert WORKER_DESCRIPTION in desc

    @allure.title(
        "4.2 Проверяет, что при наведении на иконку i тарифа Сонный отображается всплывающее окно с описанием тарифа, описание тарифа соответствует ТЗ"
    )
    @pytest.mark.xfail(reason="Описание не совпадает с ТЗ")
    def test_open_description_form_then_click_i_button_sleepy(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(ADRESS_1)
            main_page.set_adress_to(ADRESS_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
        with allure.step("Нажать кнопку Сонный"):
            main_page.click_sleppy()
            main_page.move_to_i_button()
            title = main_page.get_title_text_sleepy()
            desc = main_page.get_description_text_sleppy()
            assert main_page.get_info_tarif_card_displayed()
            assert TITLE_SLEEPY in title
            assert SLEEPY_DESCRIPTION in desc

    @allure.title(
        "4.2 Проверяет, что при наведении на иконку i тарифа Отпускной отображается всплывающее окно с описанием тарифа, описание тарифа соответствует ТЗ"
    )
    def test_open_description_form_then_click_i_button_weekendly(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(ADRESS_1)
            main_page.set_adress_to(ADRESS_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
        with allure.step("Нажать кнопку Отпускной"):
            main_page.click_weekendly()
            main_page.move_to_i_button()
            title = main_page.get_title_text_weekendly()
            desc = main_page.get_description_text_weekendly()
            assert main_page.get_info_tarif_card_displayed()
            assert TITLE_WEEKENDLY in title
            assert WEEKENDLY_DESCRIPTION in desc

    @allure.title(
        "4.2 Проверяет, что при наведении на иконку i тарифа Разговорчивый отображается всплывающее окно с описанием тарифа, описание тарифа соответствует ТЗ"
    )
    @pytest.mark.xfail(reason="Описание не совпадает с ТЗ")
    def test_open_description_form_then_click_i_button_talkative(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(ADRESS_1)
            main_page.set_adress_to(ADRESS_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
        with allure.step("Нажать кнопку Разговорчивый"):
            main_page.click_talkative()
            main_page.move_to_i_button()
            title = main_page.get_title_text_talkative()
            desc = main_page.get_description_text_talkative()
            assert main_page.get_info_tarif_card_displayed()
            assert TITLE_TALKATIVE in title
            assert TALKATIVE_DESCRIPTION in desc

    @allure.title(
        "4.2 Проверяет, что при наведении на иконку i тарифа Утешительный отображается всплывающее окно с описанием тарифа, описание тарифа соответствует ТЗ"
    )
    def test_open_description_form_then_click_i_button_comforting(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(ADRESS_1)
            main_page.set_adress_to(ADRESS_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
        with allure.step("Нажать кнопку Утешительный"):
            main_page.click_comforting()
            main_page.move_to_i_button()
            title = main_page.get_title_text_comforting()
            desc = main_page.get_description_text_comforting()
            assert main_page.get_info_tarif_card_displayed()
            assert TITLE_COMFORTING in title
            assert COMFORTING_DESCRIPTION in desc

    @allure.title(
        "4.2 Проверяет, что при наведении на иконку i тарифа Глянцевый отображается всплывающее окно с описанием тарифа, описание тарифа соответствует ТЗ"
    )
    def test_open_description_form_then_click_i_button_glossy(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(ADRESS_1)
            main_page.set_adress_to(ADRESS_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
        with allure.step("Нажать кнопку Глянцевый"):
            main_page.click_glossy()
            main_page.move_to_i_button()
            title = main_page.get_title_text_glossy()
            desc = main_page.get_description_text_glossy()
            assert main_page.get_info_tarif_card_displayed()
            assert TITLE_GLOSSY in title
            assert GLOSSY_DESCRIPTION in desc

    @allure.title(
        "4.3 Проверяет, что под тарифами отображается блок с полями Телефон, Способ оплаты, Комментарий водителю, Требования к заказу Заказ тарифа Такси"
    )
    def test_checking_data_block_under_tariffs(self, driver):
        main_page = MainPage(driver)

        with allure.step("Заполнить адреса"):
            main_page.set_adress_from(ADRESS_1)
            main_page.set_adress_to(ADRESS_2)
        with allure.step("Переключение маршрута на Быстрый"):
            main_page.click_to_fast()
        with allure.step("Нажать кнопку Вызвать такси"):
            main_page.click_call_taxi()
            main_page.scroll_to_reqs()
            assert main_page.is_enable_place_for_order()
