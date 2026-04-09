from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.action_chains import ActionChains

class BasePage:
    
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 40
        self.wait = WebDriverWait(self.driver, self.timeout)
        self.actions = ActionChains(self.driver)

    def go_to_url(self, url):
        self.driver.get(url)

    def find_element_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)
    
    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def wait_until_clickable(self, locator):
        self.wait.until(expected_conditions.element_to_be_clickable(locator))    
    
    def click_on_element(self, locator):
        self.wait.until(expected_conditions.element_to_be_clickable(locator))
        self.driver.find_element(*locator).click()   

    def add_text_to_input(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text    

    def hover_over_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.actions.move_to_element(element).perform() 

    def find_elements(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def wait_until_element_invisibility(self, locator):
        self.wait.until(expected_conditions.invisibility_of_element_located(locator))
