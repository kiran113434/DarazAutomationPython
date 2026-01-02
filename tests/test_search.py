import pytest
from data.test_data import Search_Data
from pages.search_page import  SearchPage
from utils.test_runner import create_driver
from pages.login_page import LoginPage


class TestSearch:

    def setup_method(self):
        self.driver =create_driver()
        self.search.page=SearchPage(self.driver)
        self.driver.get()
    def teardown_method (self):
        self.driver.quit()


@pytest.mark.parametrize("user_data",Test_USERS,"search_data",Search_Data)
def test_search_product(self,search_data):
    try:
        self.login_page.