import pytest
from selenium import webdriver
from pages.main_page import MainPage
from urls import URL
from data import address_1, address_2



@pytest.fixture(scope='function')
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    return page

# фикстура с заполнением полей адресов
@pytest.fixture
def adding_diff_adresses_fixture(main_page):
    main_page.go_to_url(URL)
    main_page.fill_from_input(address_1)
    main_page.fill_to_input(address_2)
    yield main_page

# фикстура с заполнением полей + клик на кнопку "Заказать такси"
@pytest.fixture
def add_addresses_click_call_taxi_fixture(main_page):
    main_page.go_to_url(URL)
    main_page.fill_from_input(address_1)
    main_page.fill_to_input(address_2)
    main_page.click_on_call_taxi_button()
    yield main_page

# фикстура со всеми шагами, необходимыми, чтобы открылось окно ожидания машины
@pytest.fixture
def fixture_to_get_to_car_waiting_window(main_page):
    main_page.go_to_url(URL)
    main_page.fill_from_input(address_1)
    main_page.fill_to_input(address_2)
    main_page.click_on_call_taxi_button()
    main_page.click_on_work_tariff()
    main_page.click_on_requirements()
    main_page.click_on_notebook_table_slider()
    main_page.click_on_order_button()
    yield main_page

