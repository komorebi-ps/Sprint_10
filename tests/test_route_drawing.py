import pytest
import allure
from urls import URL
from data import address_1, address_2

@allure.suite('Проверки отрисовки маршрута')
class TestRouteDrawing:

    @allure.step('Отрисовка маршрута на карте')
    def test_route_drawing(self, main_page):
        main_page.go_to_url(URL)
        main_page.fill_from_input(address_1)
        main_page.fill_to_input(address_2)
        point_a_is_present = main_page.find_point_a_on_map()
        point_b_is_present = main_page.find_point_b_on_map()
        assert point_a_is_present
        assert point_b_is_present

