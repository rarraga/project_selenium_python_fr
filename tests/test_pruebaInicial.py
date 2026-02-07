import pytest
from selenium import webdriver


def test_Prueba():
    driver = webdriver.Chrome
    driver.get("https://www.freerangetesters.com/")
    titulo = driver.title
    assert titulo == "Free Range Testers"
    driver.quit()