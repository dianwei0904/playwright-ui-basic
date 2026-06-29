from playwright.sync_api import Page, expect


def test_add_todo_item(page: Page):
    page.goto("https://demo.playwright.dev/todomvc/")

    todo_input = page.get_by_placeholder("What needs to be done?")
    todo_input.fill("Write Playwright UI test")
    todo_input.press("Enter")

    expect(page.get_by_text("Write Playwright UI test")).to_be_visible()
    expect(page.get_by_text("1 item left")).to_be_visible()


def test_complete_todo_item(page: Page):
    page.goto("https://demo.playwright.dev/todomvc/")

    todo_input = page.get_by_placeholder("What needs to be done?")
    todo_input.fill("Complete Playwright task")
    todo_input.press("Enter")

    page.get_by_role("checkbox", name="Toggle Todo").check()

    expect(page.get_by_text("0 items left")).to_be_visible()