import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

BASE_URL = "http://localhost:5276"


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture
def driver():
    options = Options()
    # This will make it run without displaying a window
    # options.add_argument("-headless")
    driver = webdriver.Firefox(options=options)
    driver.implicitly_wait(0)
    yield driver
    driver.quit()


results = []


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" or (report.when == "setup" and report.failed):
        marker = item.get_closest_marker("test_id")
        test_id = marker.args[0] if marker else item.name
        description = (item.function.__doc__ or "").strip()

        reason = ""
        if report.failed:
            lines = report.longreprtext.strip().splitlines()
            reason = lines[-1][:150] if lines else ""

        results.append((test_id, description, report.outcome.upper(), reason))


def pytest_terminal_summary(terminalreporter):
    tr = terminalreporter
    tr.write_sep("=", "TEST RESULTS")
    for test_id, description, outcome, reason in results:
        label = "PASS" if outcome == "PASSED" else "FAIL"
        tr.write_line(
            f"{test_id:<6} {label:<5} {description}",
            green=(label == "PASS"),
            red=(label == "FAIL"),
        )
        if reason:
            tr.write_line(f"         -> {reason}", yellow=True)

    passed = sum(1 for r in results if r[2] == "PASSED")
    tr.write_line(f"\n{passed}/{len(results)} passed")
