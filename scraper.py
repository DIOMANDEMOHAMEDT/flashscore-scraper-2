import asyncio
import json
import argparse
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

async def get_page_content(url):
    """Fetches the content of a URL using Playwright and returns the HTML."""
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        try:
            await page.goto(url, wait_until='networkidle')
            # Wait for the main match container to appear, which is more reliable than a fixed timeout
            await page.wait_for_selector("div[class*='event__match']", timeout=30000)
            content = await page.content()
            await browser.close()
            return content
        except Exception as e:
            print(f"Error fetching the page with Playwright: {e}")
            await browser.close()
            return None

def parse_matches(html):
    """Parses the HTML to find match information and returns it as a list of dicts."""
    if not html:
        return []

    soup = BeautifulSoup(html, 'html.parser')

    matches = soup.find_all('div', class_=lambda c: c and 'event__match' in c)

    if not matches:
        print("No matches found. The page structure may have changed.")
        return []

    scraped_data = []
    print(f"Found {len(matches)} matches.")
    for match in matches:
        home_participant_div = match.find('div', class_=lambda c: c and 'event__homeParticipant' in c)
        away_participant_div = match.find('div', class_=lambda c: c and 'event__awayParticipant' in c)

        home_team_name = "N/A"
        if home_participant_div:
            home_team_element = home_participant_div.find(class_='wcl-name_jjfMf')
            if home_team_element:
                home_team_name = home_team_element.text.strip()

        away_team_name = "N/A"
        if away_participant_div:
            away_team_element = away_participant_div.find(class_='wcl-name_jjfMf')
            if away_team_element:
                away_team_name = away_team_element.text.strip()

        home_score = match.find('span', class_=lambda c: c and 'event__score--home' in c)
        away_score = match.find('span', class_=lambda c: c and 'event__score--away' in c)

        home_score_val = home_score.text.strip() if home_score else "-"
        away_score_val = away_score.text.strip() if away_score else "-"

        status_div = match.find('div', class_='event__stage--block')
        status = status_div.text.strip() if status_div else "N/A"

        match_data = {
            "status": status,
            "home_team": home_team_name,
            "away_team": away_team_name,
            "home_score": home_score_val,
            "away_score": away_score_val
        }
        scraped_data.append(match_data)

    return scraped_data

def save_data_to_json(data, filename):
    """Saves the scraped data to a JSON file."""
    if not data:
        print("No data to save.")
        return

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print(f"Data successfully saved to {filename}")


async def main():
    """Main function to run the scraper."""
    parser = argparse.ArgumentParser(description="Scrape match data from flashscore.fr.")
    parser.add_argument("--output", default="matches.json", help="Name of the output JSON file (default: matches.json)")
    args = parser.parse_args()

    url = "https://www.flashscore.fr"
    html_content = await get_page_content(url)
    if html_content:
        print("Successfully fetched page content with Playwright.")
        matches_data = parse_matches(html_content)
        save_data_to_json(matches_data, args.output)

if __name__ == "__main__":
    asyncio.run(main())
