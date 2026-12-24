from playwright.sync_api import Page, expect


def test_todo(page: Page):

    page.goto("https://demo.playwright.dev/todomvc/#/")

    textbox = page.get_by_role(
        "textbox", name="What needs to be done?"
    )

    tasks = [
        "lock the door",
        "go to grocery shop",
        "Add items to cart",
        "pay the items at counter",
        "feed the dog",
        "come home"
    ]

    # Add tasks
    for task in tasks:
        textbox.fill(task)
        textbox.press("Enter")

    # Mark two tasks as completed
    page.get_by_role("listitem").filter(
        has_text="lock the door"
    ).get_by_label("Toggle Todo").check()

    page.get_by_role("listitem").filter(
        has_text="go to grocery shop"
    ).get_by_label("Toggle Todo").check()

    # Verify tasks were added
    for task in tasks:
        expect(
            page.get_by_role("listitem").filter(has_text=task)
        ).to_be_visible()

    # Verify completed tasks
    expect(
        page.get_by_role("listitem").filter(
            has_text="lock the door"
        ).get_by_label("Toggle Todo")
    ).to_be_checked()

    expect(
        page.get_by_role("listitem").filter(
            has_text="go to grocery shop"
        ).get_by_label("Toggle Todo")
    ).to_be_checked()