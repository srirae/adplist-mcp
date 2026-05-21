import asyncio
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeoutError, Error as playwrightError
from bs4 import BeautifulSoup


async def get_mentors_specific_company(name: str) -> str:
    """ Get mentors from a specific company, from an input query of company's name"""

    name = name.lower().strip()
    url = "https://adplist.org/mentors/company/"+name


    try:
        async with async_playwright() as pl:
            browser = await pl.chromium.launch(headless=True)
            page = await browser.new_page()
            await page.goto(url, wait_until = "domcontentloaded", timeout = 10000)
            list_of_mentors = await page.content()
            await browser.close()

            soup = BeautifulSoup(list_of_mentors, "html.parser")

            for html_elements in soup(["script", "style", "nav", "footer", "img"]):
                html_elements.decompose()
            

            waste = ["profile-photo-class", "average_attendance", "total_reviews", "available_asap", "has_advance_session", "new_mentor", "top_rated", "next_7_day_slots_count", "id", "legacy_id"]

            for extra in soup.find_all(class_=waste):
                extra.decompose()
            
            data = soup.get_text(separator = "\n")
            raw = data.splitlines()
            valid = []

            for line in raw:
                stripped_line = line.strip()
                if stripped_line != "":
                    valid.append(stripped_line)
            clean = "\n".join(valid)

            return clean[:10000]

    except PlaywrightTimeoutError:
        return f"The URL: {name} took too long to respond. Please try again later"
    
    except playwrightError as e:
        if "net::err_invalid_url" in str(e).lower():
            return f"The Company name you entered is wrong. Please re-try with a correct name."
        return f"Browser messed up"
        

        
