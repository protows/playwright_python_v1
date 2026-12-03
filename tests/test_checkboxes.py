from playwright.sync_api import Page, expect


def test_checkboxes(page: Page):
    page.goto("/checkboxes")
    first = page.locator("input[type=checkbox]").first
    second = page.locator("input[type=checkbox]").last

    first.check()
    expect(first).to_be_checked()

    second.uncheck()
    expect(second).not_to_be_checked()
