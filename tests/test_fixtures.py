import pytest
from selenium import webdriver
from selenium.webdriver.common.keys import Keys



@pytest.fixture(params=["Playwright", "Selenium", "Cypress"])
def termino_de_busqueda(request):
    return request.param


@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    driver.get("https://www.google.com")
    yield driver
    driver.quit()


def test_google_busqueda(browser, termino_de_busqueda):
    search_box = browser.find_element("name", "q")
    search_box.send_keys(termino_de_busqueda + Keys.RETURN)

    results = browser.find_element("id", "search")
    assert (
        len(results.find_elements("xpath", ".//div")) > 0
    ), "Hay resultados de búsqueda"