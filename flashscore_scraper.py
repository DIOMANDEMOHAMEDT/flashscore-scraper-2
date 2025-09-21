import json
from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://www.flashscore.fr")

        # Wait for a selector to ensure the page's content is loaded
        try:
            page.wait_for_selector(".sportName.soccer", timeout=20000)
        except Exception as e:
            print(f"The selector '.sportName.soccer' was not found. The page structure may have changed. Error: {e}")

        # Get the page's HTML content and save it to a file for inspection
        html_content = page.content()
        with open("flashscore_page.html", "w", encoding="utf-8") as f:
            f.write(html_content)

        print("Page HTML content saved to flashscore_page.html")

        browser.close()

if __name__ == "__main__":
    main()
