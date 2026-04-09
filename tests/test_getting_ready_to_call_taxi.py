import pytest
import allure

@allure.suite('Проверки подготовки к заказу такси')
class TestGettingReadyToCallTaxi:
    
    @allure.title('Смена активного таба и пересчет времени при переключении между видами маршрута Оптимальный/Быстрый')
    def test_active_tab_and_price_time_change_to_optimal(self, main_page, adding_diff_adresses_fixture):
        main_page.check_quick_tariff_tab_active()
        quick = main_page.check_quick_tariff_price_time()
        main_page.click_on_optimal_tariff()
        optimal_tariff_is_active = main_page.check_optimal_tariff_tab_active()
        optimal = main_page.check_optimal_tariff_price_time()
        assert quick != optimal
        assert optimal_tariff_is_active


    @allure.step('При переключении на вид маршрута Свой происходит смена активного таба и становятся активны типы передвижения')    
    def test_active_tab_and_types__when_change_to_mine(self, main_page, adding_diff_adresses_fixture):        
        main_page.click_on_mine_tariff()
        mine_tab_is_active = main_page.check_mine_tariff_tab_active()
        types_are_active = main_page.types_are_active_if_mine_tariff()
        assert mine_tab_is_active
        assert types_are_active


    @allure.step('При выборе вида маршрута Быстрый активна кнопка Вызвать такси')
    def test_call_taxi_button_active_if_mine_tariff(self, main_page, adding_diff_adresses_fixture):
        taxi_button = main_page.check_call_taxi_button()
        assert taxi_button   


    @allure.step('При выборе вида маршрута Свой, типа передвижения Драйв активна кнопка Забронировать')
    def test_book_button_active_if_mine_tariff_drive(self, main_page, adding_diff_adresses_fixture):  
        main_page.click_on_mine_tariff()
        main_page.click_on_drive_type()
        book_button = main_page.check_drive_book_button()
        assert book_button








