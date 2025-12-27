# write testcases for the login .
import pytest

@pytest.fixture(scope="function")
def anotherfix():
    print("this is to test the yield concept")
    yield
    print("successfully learnt the yield concept")


@pytest.fixture(scope="module")
def anotherway():
    print("The user tries to login with mobile number")
    return "pass"


def test_log(anotherway,anotherfix) :
    print("Login with valid user credentials")
    assert anotherway == "pass"


def test_log2(globalfile,anotherfix):
    print("Click forgot password, if user forgot the password")
