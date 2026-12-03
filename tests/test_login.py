import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    lp = LoginPage(page)
    lp.open()
    return lp


def test_login_page_title(login_page: LoginPage):
    expect(login_page.page.locator("h2")).to_have_text("Login Page")


def test_valid_login(login_page: LoginPage):
    login_page.login("fakseUser", "fakePass")
    expect(login_page.flash_message).to_contain_text("You logged into a secure area!")
    expect(login_page.page).to_have_url("/secure")


def test_invalid_username(login_page: LoginPage):
    login_page.login("wrong_user", "SuperSecretPassword!")
    expect(login_page.flash_message).to_contain_text("Your username is invalid!")


def test_invalid_password(login_page: LoginPage):
    login_page.login("tomsmith", "wrong_password")
    expect(login_page.flash_message).to_contain_text("Your password is invalid!")


def test_logout(login_page: LoginPage):
    login_page.login("tomsmith", "SuperSecretPassword!")
    login_page.page.get_by_role("link", name="Logout").click()
    expect(login_page.flash_message).to_contain_text("You logged out of the secure area!")
