import pytest


@pytest.fixture(scope="session")
def globalfile():
    print("Launch the browser")