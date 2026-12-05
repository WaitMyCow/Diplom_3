import pytest

from driver import get_driver


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    driver = get_driver(request.param)

    yield driver

    driver.quit()