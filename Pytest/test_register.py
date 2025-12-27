import pytest

# run via the terminal along with the file name
#pytest.mark.skip & pytest.mark.smoke
# run the single  testcase alone in the terminal

@pytest.mark.smoke
def test_reg():
    print("the user need a valid Email id ")

@pytest.mark.smoke
def test_reg2():
    print("The user need a valid mobile number")

@pytest.mark.skip
def test_reg3():
    print("The user need a valid id")
