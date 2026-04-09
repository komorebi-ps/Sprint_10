import pytest
import allure
from data import work_tariff, sleepy_tariff, holiday_tariff, talkative_tariff, comforting_tariff, shiny_tariff

@allure.suite('Проверки заказа такси')
class TestTaxiTariffOrder:

    @allure.title('Открывается форма заказа со всеми 6 тарифами')
    def test_order_form_with_all_tariffs(self, main_page, add_addresses_click_call_taxi_fixture):
        main_page.check_tariff_picker()
        all_tariffs_are_present = main_page.check_all_tariffs()
        assert all_tariffs_are_present


    @allure.title('Из 6 тарифов только один активный')
    def test_only_one_tariff_active(self, main_page, add_addresses_click_call_taxi_fixture):
        container = main_page.get_tariff_container()
        all_tariffs = main_page.get_all_tariffs(container)
        active_tariffs = main_page.get_active_tariffs(container)
        assert len(all_tariffs) == 6
        assert len(active_tariffs) == 1


    @allure.title('Появление туллтипа с корректным описанием тарифа Рабочий при наведении на иконку i')
    def test_work_tariff_desctription(self, main_page, add_addresses_click_call_taxi_fixture):  
        main_page.hover_over_work_tariff()
        description = main_page.check_tariff_description()
        assert description == work_tariff


    @allure.title('Появление туллтипа с корректным описанием тарифа Сонный при наведении на иконку i')
    @pytest.mark.xfail(reason="Некорректное описание - перепутано с тарифом Разговорчивый") 
    def test_sleepy_tariff_desctription(self, main_page, add_addresses_click_call_taxi_fixture):  
        main_page.click_on_sleepy_tariff()
        main_page.hover_over_sleepy_tariff()
        description = main_page.check_tariff_description()
        assert description == sleepy_tariff   
        

    @allure.title('Появление туллтипа с корректным описанием тарифа Отпускной при наведении на иконку i')
    def test_holiday_tariff_desctription(self, main_page, add_addresses_click_call_taxi_fixture):  
        main_page.click_on_holiday_tariff()
        main_page.hover_over_holiday_tariff()
        description = main_page.check_tariff_description()
        assert description == holiday_tariff 

    @pytest.mark.xfail(reason="Некорректное описание - перепутано с тарифом Сонный") 
    @allure.title('Появление туллтипа с корректным описанием Разговорчивый при наведении на иконку i')
    def test_talkative_tariff_desctription(self, main_page, add_addresses_click_call_taxi_fixture):  
        main_page.click_on_talkative_tariff()
        main_page.hover_over_talkative_tariff()
        description = main_page.check_tariff_description()
        assert description == talkative_tariff


    @allure.title('Появление туллтипа с корректным описанием тарифа Утешительный при наведении на иконку i')
    def test_comforting_tariff_desctription(self, main_page, add_addresses_click_call_taxi_fixture):  
        main_page.click_on_comforting_tariff()
        main_page.hover_over_comforting_tariff()
        description = main_page.check_tariff_description()
        assert description == comforting_tariff
 

    @allure.title('Появление туллтипа с корректным описанием тарифа Глянцевый при наведении на иконку i')
    def test_shiny_tariff_desctription(self, main_page, add_addresses_click_call_taxi_fixture):  
        main_page.click_on_shiny_tariff()
        main_page.hover_over_shiny_tariff()
        description = main_page.check_tariff_description()
        assert description == shiny_tariff


    @allure.title('Отображение блока с полями Телефон, Способ оплаты, Комментарий водителю, Требования к заказу')
    def test_order_taxi_form_has_all_needed_fields(self, main_page, add_addresses_click_call_taxi_fixture):  
        all_fields_are_present = main_page.check_all_fields_for_order_taxi_form()
        assert all_fields_are_present


    @allure.title('Проверка элементов в окне ожидания машины')
    def test_car_waiting_window_elements_are_present(self, main_page, fixture_to_get_to_car_waiting_window):  
        all_elements_are_present = main_page.check_all_elements_in_car_waiting_window()
        assert all_elements_are_present


    @allure.title('Проверка элементов в окне совершенного заказа')
    def test_order_window_elements_are_present(self, main_page, fixture_to_get_to_car_waiting_window): 
        main_page.wait_until_timer_dessapears()
        all_elements_are_present = main_page.check_all_elements_in_order_window()
        assert all_elements_are_present 

    @allure.title('В блоке "Еще про поездку" указана стоимость, которая была при выборе тарифа')
    def test_order_price_same_as_tariff_price(self, main_page, adding_diff_adresses_fixture): 

        tariff_price = main_page.get_work_tariff_price()
        main_page.click_on_call_taxi_button()
        main_page.click_on_work_tariff()
        main_page.click_on_requirements()
        main_page.click_on_notebook_table_slider()
        main_page.click_on_order_button()    
        main_page.wait_until_timer_dessapears()
        main_page.click_on_details_button()
        order_price = main_page.get_order_price()
        assert tariff_price == order_price


    @pytest.mark.xfail(reason="Кнопка Отмена не работает, окно не закрывается") 
    @allure.title('Окно заказа закрыается после клика на кнопку "Отмена"')
    def test_order_window_closes(self, main_page, fixture_to_get_to_car_waiting_window): 
        main_page.car_waiting_window_check()
        main_page.wait_until_timer_dessapears()
        main_page.click_on_cancel_button_in_order_window()
        window_is_closed = main_page.wait_until_order_window_closes()
        assert window_is_closed






