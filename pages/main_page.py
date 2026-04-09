from pages.base_page import BasePage
import allure
from locators.main_page_locators import MainPageLocators
import re


class MainPage(BasePage):

    @allure.step('Заполнение поля "Откуда"')
    def fill_from_input(self, address):
        self.add_text_to_input(MainPageLocators.FROM_INPUT, address)

    @allure.step('Заполнение поля "Куда"')    
    def fill_to_input(self, address):
        self.add_text_to_input(MainPageLocators.TO_INPUT, address)

    @allure.step('Поиск точки A на карте')
    def find_point_a_on_map(self):
        return self.find_element_with_wait(MainPageLocators.POINT_A_ON_MAP)
    
    @allure.step('Поиск точки B на карте')
    def find_point_b_on_map(self):
        return self.find_element_with_wait(MainPageLocators.POINT_B_ON_MAP)   
    
    @allure.step('Поиск блока с выбором маршрута')
    def check_route_picking_area(self):
        return self.find_element_with_wait(MainPageLocators.ROUTE_PICKING_AREA)
    
    @allure.step('Поиск текста в блоке маршрута после ввода двух одинаковых адресов')
    def check_text_when_same_addresses(self):
        text_1 = self.find_element_with_wait(MainPageLocators.AUTO_FREE_TEXT)
        text_2 = self.find_element_with_wait(MainPageLocators.DURATION_0_TEXT)
        return text_1, text_2

    @allure.step('Проверка активности таба при выбранном Быстром тарифе')
    def check_quick_tariff_tab_active(self):
        return self.find_element_with_wait(MainPageLocators.QUICK_TARIFF_ACTIVE)

    @allure.step('Проверка цены и времени Быстрого тарифа')
    def check_quick_tariff_price_time(self):
        price = self.find_element_with_wait(MainPageLocators.QUICK_TARIFF_RPICE)
        time = self.find_element_with_wait(MainPageLocators.QUICK_TARIFF_TIME)
        return price.text, time.text
    
    @allure.step('Клик на тариф Оптимальный')
    def click_on_optimal_tariff(self):
        self.click_on_element(MainPageLocators.OPTIMAL_TARIFF_BUTTON)

    @allure.step('Проверка активности таба при выбранном Оптимальном тарифе')
    def check_optimal_tariff_tab_active(self):
        return self.find_element_with_wait(MainPageLocators.OPTIMAL_TARIFF_ACTIVE)   
    
    @allure.step('Проверка цены и времени Оптимального тарифа')
    def check_optimal_tariff_price_time(self):
        price = self.find_element_with_wait(MainPageLocators.OPTIMAL_TARIFF_PRICE)
        time = self.find_element_with_wait(MainPageLocators.OPTIMAL_TARIFF_TIME)
        return price.text, time.text

    @allure.step('Клик на тариф Свой')
    def click_on_mine_tariff(self):
        self.click_on_element(MainPageLocators.MINE_TARIFF_BUTTON)

    @allure.step('Проверка активности таба при выбранном Своем тарифе')
    def check_mine_tariff_tab_active(self):
        return self.find_element_with_wait(MainPageLocators.MINE_TARIFF_ACTIVE)       

    @allure.step('Проверка активности типов передвижения при выбранном тарифе "Свой"')    
    def types_are_active_if_mine_tariff(self):
        car = self.find_element_with_wait(MainPageLocators.TYPE_CAR_ACTIVE)
        walk = self.find_element_with_wait(MainPageLocators.TYPE_WALK_ACTIVE)
        taxi = self.find_element_with_wait(MainPageLocators.TYPE_TAXI_ACTIVE)
        bicycle = self.find_element_with_wait(MainPageLocators.TYPE_BICYCLE_ACTIVE)
        scooter = self.find_element_with_wait(MainPageLocators.TYPE_SCOOTER_ACTVIE)
        drive = self.find_element_with_wait(MainPageLocators.TYPE_DRIVE_ACTIVE)
        return car, walk, taxi, bicycle, scooter, drive
    
    @allure.step('Проверка активности кнопки "Вызвать такси"')
    def check_call_taxi_button(self):
        return self.find_element_with_wait(MainPageLocators.CALL_TAXI_BUTTON)
    
    @allure.step('Клик на Драйв')
    def click_on_drive_type(self):
        self.click_on_element(MainPageLocators.TYPE_DRIVE_BUTTON)

    @allure.step('Проверка активности кнопки "Забронировать"')    
    def check_drive_book_button(self):
        return self.find_element_with_wait(MainPageLocators.DRIVE_BOOK_BUTTON)
    
    @allure.step('Клик на кнопку "Вызвать такси"')
    def click_on_call_taxi_button(self):
        self.click_on_element(MainPageLocators.CALL_TAXI_BUTTON)

    @allure.step('Проверка отображения блока с тарифами')
    def check_tariff_picker(self):
        return self.find_element_with_wait(MainPageLocators.TARIFF_PICKER_SHOWN)

    @allure.step('Получение всех 6 тарифов в блоке с тарифами такси')
    def check_all_tariffs(self):
        work_tariff = self.find_element_with_wait(MainPageLocators.WORK_TARIFF)
        sleepy_tariff = self.find_element_with_wait(MainPageLocators.SLEEPY_TARIFF)
        holiday_tariff = self.find_element_with_wait(MainPageLocators.HOLIDAY_TARIFF)
        talkative_tariff = self.find_element_with_wait(MainPageLocators.TALKATIVE_TARIFF)
        comforting_tariff = self.find_element_with_wait(MainPageLocators.COMFORTING_TARIFF)
        shiny_tariff = self.find_element_with_wait(MainPageLocators.SHINY_TARIFF)
        return (
            work_tariff,
            sleepy_tariff,
            holiday_tariff,
            talkative_tariff,
            comforting_tariff,
            shiny_tariff
        )
    
    @allure.step('Получение контейнера с тарифами')
    def get_tariff_container(self):
        return self.find_element_with_wait(MainPageLocators.TARIFFS_CONTAINER)
    
    @allure.step('Поиск всех тарифов в контейнере')
    def get_all_tariffs(self, container):
        return container.find_elements(*MainPageLocators.ALL_TARIFFS)
    
    @allure.step('Поиск активных тарифов в контейнере')
    def get_active_tariffs(self, container):
        return container.find_elements(*MainPageLocators.ACTIVE_TARIFF)
    
    @allure.step('Наведение мыши на i тарифа Рабочий')
    def hover_over_work_tariff(self):
        self.hover_over_element(MainPageLocators.WORK_TARIFF_INFO_ICON)

    @allure.step('Получение описания тарифа на туллтипе')
    def check_tariff_description(self):
        return self.get_text_from_element(MainPageLocators.TOOLTIP_TARIFF_DESCRIPTION)

    @allure.step('Наведение мыши на i тарифа Сонный')
    def hover_over_sleepy_tariff(self):
        self.hover_over_element(MainPageLocators.SLEEPY_TARIFF_INFO_ICON)

    @allure.step('Наведение мыши на i тарифа Отпускной')
    def hover_over_holiday_tariff(self):
        self.hover_over_element(MainPageLocators.HOLIDAY_TARIFF_INFO_ICON)

    @allure.step('Наведение мыши на i тарифа Разговорчивый')
    def hover_over_talkative_tariff(self):
        self.hover_over_element(MainPageLocators.TALKATIVE_TARIFF_INFO_ICON)    

    @allure.step('Наведение мыши на i тарифа Утешительный')
    def hover_over_comforting_tariff(self):
        self.hover_over_element(MainPageLocators.COMFORTING_TARIFF_INFO_ICON)   

    @allure.step('Наведение мыши на i тарифа Глянцевый')
    def hover_over_shiny_tariff(self):
        self.hover_over_element(MainPageLocators.SHINY_TARIFF_INFO_ICON)      

    @allure.step('Клик на тариф Рабочий')  
    def click_on_work_tariff(self):
        self.click_on_element(MainPageLocators.WORK_TARIFF)    

    @allure.step('Клик на тариф Сонный')  
    def click_on_sleepy_tariff(self):
        self.click_on_element(MainPageLocators.SLEEPY_TARIFF)    

    @allure.step('Клик на тариф Отпускной')  
    def click_on_holiday_tariff(self):
        self.click_on_element(MainPageLocators.HOLIDAY_TARIFF)  

    @allure.step('Клик на тариф Разговорчивый')  
    def click_on_talkative_tariff(self):
        self.click_on_element(MainPageLocators.TALKATIVE_TARIFF)  

    @allure.step('Клик на тариф Утешительный')  
    def click_on_comforting_tariff(self):
        self.click_on_element(MainPageLocators.COMFORTING_TARIFF)  

    @allure.step('Клик на тариф Глянцевый')  
    def click_on_shiny_tariff(self):
        self.click_on_element(MainPageLocators.SHINY_TARIFF)  

    @allure.step('Получение всех полей в блоке заказа такси')
    def check_all_fields_for_order_taxi_form(self):
        phone = self.find_element_with_wait(MainPageLocators.PHONE_BUTTON)
        payment_method = self.find_element_with_wait(MainPageLocators.PAYMENT_METHOD)
        comment = self.find_element_with_wait(MainPageLocators.COMMENT)
        order_requirements = self.find_element_with_wait(MainPageLocators.ORDER_REQUIREMENTS)
        return (
            phone,
            payment_method,
            comment,
            order_requirements
        )

    @allure.title('Клик на кнопку "Ввести номер и заказать"')
    def click_on_order_button(self):
        self.click_on_element(MainPageLocators.ORDER_BUTTON)

    @allure.step('Клик на слайдер "Столик для ноутбука"')
    def click_on_notebook_table_slider(self):
        self.click_on_element(MainPageLocators.NOTEBOOK_TABLE_SLIDER)

    @allure.step('Получение всех элементов в окне ожидания машины')
    def check_all_elements_in_car_waiting_window(self):
        header = self.find_element_with_wait(MainPageLocators.WAITING_FOR_CAR_HEADER)
        timer = self.find_element_with_wait(MainPageLocators.ORDER_TIMER)
        cancel_button = self.find_element_with_wait(MainPageLocators.CANCEL_BUTTON_PLACEMENT)
        details_button = self.find_element_with_wait(MainPageLocators.DETAILS_BUTTON_PLACEMENT)
        return (
            header,
            timer,
            cancel_button,
            details_button
        )
    
    @allure.step('Клик на "Требования к заказу"')
    def click_on_requirements(self):
        self.click_on_element(MainPageLocators.ORDER_REQUIREMENTS)

    @allure.step('Ожидание исчезновения таймера')
    def wait_until_timer_dessapears(self):
        self.wait_until_element_invisibility(MainPageLocators.ORDER_TIMER)

    @allure.step('Получение всех элементов в окне заказа')
    def check_all_elements_in_order_window(self):
        cancel_button = self.find_element_with_wait(MainPageLocators.CANCEL_BUTTON)
        details_button = self.find_element_with_wait(MainPageLocators.DETAILS_BUTTON)
        order_window_header = self.find_element_with_wait(MainPageLocators.ORDER_WINDOW_HEADER)
        order_number = self.find_element_with_wait(MainPageLocators.ORDER_NUMBER)
        tariff_img = self.find_element_with_wait(MainPageLocators.CAR_IMG)
        driver_photo = self.find_element_with_wait(MainPageLocators.DRIVER_PHOTO)
        driver_name = self.find_element_with_wait(MainPageLocators.DRIVER_NAME)
        driver_rating = self.find_element_with_wait(MainPageLocators.DRIVER_RATING)
        return (
            cancel_button,
            details_button,
            order_window_header,
            order_number,
            tariff_img,
            driver_photo,
            driver_name,
            driver_rating
        )

    @allure.step('Получение цены заказа в окне заказа')
    def get_order_price(self):
        text = self.get_text_from_element(MainPageLocators.ORDER_PRICE)
        price = re.search(r'(\d+)', text).group(1)
        return price
    
    @allure.step('Получение цены поездки по Тарифу Рабочий')
    def get_work_tariff_price(self):
        text = self.get_text_from_element(MainPageLocators.WORK_TARIFF_PRICE)
        price = re.search(r'(\d+)', text).group(1)
        return price       

    @allure.step('Клик на кнопку "Отмена" в окне заказа')
    def click_on_cancel_button_in_order_window(self):
        self.click_on_element(MainPageLocators.CANCEL_BUTTON)

    @allure.step('Ожидание закрытия окна заказа')
    def wait_until_order_window_closes(self):
        self.wait_until_element_invisibility(MainPageLocators.ORDER_WINDOW)
        return True
        
    @allure.step('Поиск окна ожидания машины')    
    def car_waiting_window_check(self):
        return self.find_element_with_wait(MainPageLocators.ORDER_WINDOW)
    
    @allure.step('Клик на кнопку "Детали" в окне заказа')
    def click_on_details_button(self):
        self.click_on_element(MainPageLocators.DETAILS_BUTTON)




        


    
    
