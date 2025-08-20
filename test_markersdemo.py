import pytest

@pytest.mark.smoke
def test_login():
    print("Login successful")

@pytest.mark.regression
def test_addProduct():
    print("add product")

@pytest.mark.smoke
def test_logout():
    print("logout")