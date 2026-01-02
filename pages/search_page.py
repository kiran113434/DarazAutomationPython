from base_page import BasePage
from base_page import BasePage

class Search (BasePage):
    Search_INPUT=(By.XPATH,"//input[@placeholder='search in daraz']")
    def __init__ (self,driver):
        super().__init__(driver)
    def search_product(self,product_name):
        self.enter_text(self,SEARCH_INPUT,produce_name)
