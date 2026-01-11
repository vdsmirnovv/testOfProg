import pathlib
import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    d = webdriver.Safari()
    yield d
    d.quit()


@pytest.fixture
def contact_url():
    root = pathlib.Path(__file__).resolve().parents[1]
    html_path = root / "contact.html"
    return html_path.as_uri()

def pytest_runtest_logreport(report):
    if report.when == "call":
        if report.passed:
            print(f"\n[PASS] Тест {report.nodeid} успешно выполнен")
        elif report.failed:
            print(f"\n[FAIL] Тест {report.nodeid} завершился с ошибкой")

