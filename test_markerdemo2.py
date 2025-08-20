from operator import truediv

import pytest
import sys

@pytest.mark.skip
def test_login():
    print("Login successful")

@pytest.mark.skipif(sys.version_info < (3, 14),reason="requires Python 3.6 or higher")
def test_addProduct():
    print("add product")

@pytest.mark.xfail
def test_logout():
    assert True
    print("logout")

@pytest.mark.usefixtures
def test_closeApplication():
    assert True
    print("Close the application")

