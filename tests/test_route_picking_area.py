import pytest
import allure
from urls import URL
from data import address_1, address_2

@allure.suite('Проверки отрисовки блока с выбором маршрута')
class TestRoutePickingArea:

    @allure.title('Отображение блока с выбором маршрута после ввода двух разных адресов в поля "Откуда" и "Куда"')
    def test_route_picking_area_drawing_diff_addresses(self, main_page):
        main_page.go_to_url(URL)
        main_page.fill_from_input(address_1)
        main_page.fill_to_input(address_2)
        route_picking_area_is_dispalyed = main_page.check_route_picking_area()
        assert route_picking_area_is_dispalyed

    @allure.title('Отображение блока с выбором маршрута после ввода одинаковых адресов в поля "Откуда" и "Куда"')
    def test_route_picking_area_drawing_same_addresses(self, main_page):
        main_page.go_to_url(URL)
        main_page.fill_from_input(address_1)
        main_page.fill_to_input(address_1)
        expected_text_is_present = main_page.check_text_when_same_addresses()
        assert expected_text_is_present