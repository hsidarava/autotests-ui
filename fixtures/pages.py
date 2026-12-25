import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from pages.dashboard_page import DashboardPage


@pytest.fixture
def login_page(chromium_page: Page):
    return LoginPage(chromium_page)


@pytest.fixture
def registration_page(chromium_page: Page):
    return RegistrationPage(chromium_page)


@pytest.fixture
def dashboard_page(chromium_page: Page):
    return DashboardPage(chromium_page)