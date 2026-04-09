from selenium.webdriver.common.by import By
from data import point_A, point_B, quick_tariff, optimal_tariff


class MainPageLocators: 

    FROM_INPUT = (By.ID, "from")
    TO_INPUT = (By.ID, "to")
    POINT_A_ON_MAP = (By.XPATH, f"//ymaps[text()='{point_A}']")
    POINT_B_ON_MAP = (By.XPATH, f"//ymaps[text()='{point_B}']")

    ROUTE_PICKING_AREA = (By.XPATH, "//div[@class='type-picker shown']")
    AUTO_FREE_TEXT = (By.XPATH, "//div[text()='Авто Бесплатно']")
    DURATION_0_TEXT = (By.XPATH, "//div[text()='В пути 0 мин.']")

    OPTIMAL_TARIFF_BUTTON = (By.XPATH, "//div[text()='Оптимальный']")
    QUICK_TARIFF_BUTTON = (By.XPATH, "//div[text()='Быстрый']")
    MINE_TARIFF_BUTTON = (By.XPATH, "//div[text()='Свой']")

    OPTIMAL_TARIFF_ACTIVE = (By.XPATH, "//div[@class='mode active' and text()='Оптимальный']")
    QUICK_TARIFF_ACTIVE = (By.XPATH, "//div[@class='mode active' and text()='Быстрый']")
    MINE_TARIFF_ACTIVE = (By.XPATH, "//div[@class='mode active' and text()='Свой']")

    OPTIMAL_TARIFF_PRICE = (By.XPATH, f"//div[text()='{optimal_tariff['price']}']")
    OPTIMAL_TARIFF_TIME = (By.XPATH, f"//div[text()='{optimal_tariff['time']}']")
    QUICK_TARIFF_RPICE = (By.XPATH, f"//div[text()='{quick_tariff['price']}']")
    QUICK_TARIFF_TIME = (By.XPATH, f"//div[text()='{quick_tariff['time']}']")

    # локаторы для типов передвижения после выбора тарифа Свой
    TYPE_CAR_ACTIVE = (By.XPATH, "//div[@class='types-container']/div[@class='type'][1]")
    TYPE_WALK_ACTIVE = (By.XPATH, "//div[@class='types-container']/div[@class='type'][2]")
    TYPE_TAXI_ACTIVE = (By.XPATH, "//div[@class='types-container']/div[@class='type active']")
    TYPE_BICYCLE_ACTIVE = (By.XPATH, "//div[@class='types-container']/div[@class='type'][3]")
    TYPE_SCOOTER_ACTVIE = (By.XPATH, "//div[@class='types-container']/div[@class='type'][4]")
    TYPE_DRIVE_ACTIVE = (By.XPATH, "//div[@class='types-container']/div[@class='type drive']")

    CALL_TAXI_BUTTON = (By.XPATH, "//button[text()='Вызвать такси']")
    TYPE_DRIVE_BUTTON = (By.XPATH, "//div[@class='type drive']")
    DRIVE_BOOK_BUTTON = (By.XPATH, "//button[text()='Забронировать']")

    TARIFF_PICKER_SHOWN = (By.XPATH, "//div[@class='tariff-picker shown']") # блок с тарифами
    # тарифы такси
    WORK_TARIFF = (By.XPATH, "//div[@class='tariff-cards']//div[@class='tcard-title' and text()='Рабочий']")
    SLEEPY_TARIFF = (By.XPATH, "//div[@class='tariff-cards']//div[@class='tcard-title' and text()='Сонный']")
    HOLIDAY_TARIFF = (By.XPATH, "//div[@class='tariff-cards']//div[@class='tcard-title' and text()='Отпускной']")
    TALKATIVE_TARIFF = (By.XPATH, "//div[@class='tariff-cards']//div[@class='tcard-title' and text()='Разговорчивый']")
    COMFORTING_TARIFF = (By.XPATH, "//div[@class='tariff-cards']//div[@class='tcard-title' and text()='Утешительный']")
    SHINY_TARIFF = (By.XPATH, "//div[@class='tariff-cards']//div[@class='tcard-title' and text()='Глянцевый']")

    TARIFFS_CONTAINER = (By.XPATH, "//div[@class='tariff-cards']") # контейнер с тарифами
    ALL_TARIFFS = (By.XPATH, ".//div[@class='tcard' or @class='tcard active']") # все тарифы 
    ACTIVE_TARIFF = (By.XPATH, ".//div[contains(@class, 'tcard active')]") # активный тариф

    # иконки i тарифов
    WORK_TARIFF_INFO_ICON = (By.XPATH, "//div[text()='Рабочий']/preceding-sibling::button")
    SLEEPY_TARIFF_INFO_ICON = (By.XPATH, "//div[text()='Сонный']/preceding-sibling::button")
    HOLIDAY_TARIFF_INFO_ICON = (By.XPATH, "//div[text()='Отпускной']/preceding-sibling::button")
    TALKATIVE_TARIFF_INFO_ICON = (By.XPATH, "//div[text()='Разговорчивый']/preceding-sibling::button")
    COMFORTING_TARIFF_INFO_ICON = (By.XPATH, "//div[text()='Утешительный']/preceding-sibling::button")
    SHINY_TARIFF_INFO_ICON = (By.XPATH, "//div[text()='Глянцевый']/preceding-sibling::button")

    # описание тарифа в в окне туллтипа
    TOOLTIP_TARIFF_DESCRIPTION = (By.XPATH, "//div[contains(@class, 'show') and contains(@class, 'i-floating-tooltip')]/div/div[2]")

    # блок заказа такси
    PHONE_BUTTON = (By.XPATH, "//div[text()='Телефон']")
    PAYMENT_METHOD = (By.XPATH, "//div[@class='pp-text' and text()='Способ оплаты']")
    COMMENT = (By.ID, 'comment')
    ORDER_REQUIREMENTS = (By.XPATH, "//div[text()='Требования к заказу']/..")
    ORDER_BUTTON = (By.XPATH, "//span[text()='Ввести номер и заказать']")
    # требования к заказу
    NOTEBOOK_TABLE_SLIDER = (By.XPATH, "//*[text()='Столик для ноутбука']/following-sibling::div/div")

    # окно ожидания машины
    WAITING_FOR_CAR_HEADER = (By.XPATH, "//*[@class='order-header-title']")
    ORDER_TIMER = (By.XPATH, "//*[@class='order-header-time']")
    CANCEL_BUTTON_PLACEMENT = (By.XPATH, "//div[@class='order-buttons']/div/div[text()='Отменить']")
    DETAILS_BUTTON_PLACEMENT = (By.XPATH, "//div[@class='order-buttons']/div[2]/div[text()='Детали']")

    # окно заказа
    ORDER_WINDOW_HEADER = (By.XPATH, "//div[@class='order-header-title' and contains(., ' мин. и приедет')]")
    ORDER_NUMBER = (By.XPATH, "//div[@class='order-number']")
    CAR_IMG = (By.XPATH, "//img[@alt='Car']")
    DRIVER_RATING = (By.XPATH, "//div[@class='order-btn-rating']")
    DRIVER_PHOTO = (By.XPATH, "//div[@class='order-button']/img")
    DRIVER_NAME = (By.XPATH, "//div[@class='order-button']/following-sibling::div[normalize-space(text()) != '']")
    DETAILS_BUTTON = (By.XPATH, "//div[text()='Детали']//preceding-sibling::button")
    CANCEL_BUTTON = (By.XPATH, "//div[text()='Отменить']/preceding-sibling::button")

    ORDER_PRICE = (By.XPATH, "//div[text()='Еще про поездку']/following-sibling::div[@class='o-d-sh']")
    WORK_TARIFF_PRICE = (By.XPATH, "//div[@class='results-text']/div[1]")
    ORDER_WINDOW = (By.XPATH, "//*[@class='order_body']")





