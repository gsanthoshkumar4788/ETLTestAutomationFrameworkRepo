import pytest


@pytest.fixture
def setup():
    print("start the browser")
    driver=WebDriver.Chrome(ChromeDriverManager().install())
    driver.maximize_window()
    yield
    driver.quit()
    print("close the browser")

def test_1(setup):
    driver.get("http://www.facebook.com")
    print("Test 1 executed")

def test_2(setup):
    driver.get("https://google.com")
    print("Test 2 executed")

def test_3(setup):
    driver.get("https://gmail.com")
    print("Test 3 executed")


