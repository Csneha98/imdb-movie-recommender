"""
IMDB Movie Scraper - 2024 Movies
Scrapes movie names and storylines from IMDB using Selenium.
"""

import time
import csv
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException


def setup_driver():
    """Configure and return a headless Chrome WebDriver."""
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
    driver = webdriver.Chrome(options=chrome_options)
    return driver


def get_movie_links(driver, url, max_movies=100):
    """
    Scrape movie links from the IMDB 2024 movies list page.

    Args:
        driver: Selenium WebDriver instance
        url: IMDB URL for 2024 movies
        max_movies: Maximum number of movies to scrape

    Returns:
        List of movie detail page URLs
    """
    print(f"[INFO] Opening IMDB URL: {url}")
    driver.get(url)
    time.sleep(3)

    movie_links = []
    try:
        wait = WebDriverWait(driver, 15)
        # IMDB uses anchor tags with '/title/' in href for movie pages
        anchors = wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, 'a[href*="/title/tt"]')
            )
        )
        seen = set()
        for a in anchors:
            href = a.get_attribute("href")
            if href and "/title/tt" in href and href not in seen:
                # Normalize to base title URL
                base = href.split("?")[0].rstrip("/")
                if base not in seen:
                    seen.add(base)
                    movie_links.append(base)
            if len(movie_links) >= max_movies:
                break
    except TimeoutException:
        print("[WARNING] Timed out waiting for movie links.")

    print(f"[INFO] Found {len(movie_links)} movie links.")
    return movie_links


def scrape_movie_details(driver, url):
    """
    Extract movie name and storyline from an IMDB movie detail page.

    Args:
        driver: Selenium WebDriver instance
        url: IMDB movie detail URL

    Returns:
        dict with 'movie_name' and 'storyline' keys, or None if scraping fails
    """
    try:
        driver.get(url)
        time.sleep(2)

        # --- Movie Name ---
        try:
            name_el = driver.find_element(
                By.CSS_SELECTOR, 'h1[data-testid="hero__pageTitle"] span'
            )
            movie_name = name_el.text.strip()
        except NoSuchElementException:
            movie_name = "Unknown"

        # --- Storyline / Plot Summary ---
        storyline = ""
        selectors = [
            'span[data-testid="plot-xl"]',
            'span[data-testid="plot-l"]',
            'span[data-testid="plot-xs_to_m"]',
            ".GenresAndPlot__TextContainerBreakpointXL",
            'p[data-testid="plot"] span',
        ]
        for selector in selectors:
            try:
                el = driver.find_element(By.CSS_SELECTOR, selector)
                storyline = el.text.strip()
                if storyline:
                    break
            except NoSuchElementException:
                continue

        if not storyline:
            print(f"  [SKIP] No storyline found for: {movie_name}")
            return None

        print(f"  [OK] {movie_name}")
        return {"movie_name": movie_name, "storyline": storyline}

    except Exception as e:
        print(f"  [ERROR] {url} — {e}")
        return None


def save_to_csv(movies, filepath="imdb_2024_movies.csv"):
    """Save scraped movie data to a CSV file."""
    os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else ".", exist_ok=True)
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["movie_name", "storyline"])
        writer.writeheader()
        writer.writerows(movies)
    print(f"[INFO] Saved {len(movies)} movies to '{filepath}'")


def main():
    # IMDB 2024 popular movies URL
    IMDB_URL = (
        "https://www.imdb.com/search/title/"
        "?title_type=feature&release_date=2024-01-01,2024-12-31"
        "&sort=num_votes,desc&count=100"
    )
    OUTPUT_CSV = "data/imdb_2024_movies.csv"
    MAX_MOVIES = 100

    driver = setup_driver()
    movies = []

    try:
        links = get_movie_links(driver, IMDB_URL, max_movies=MAX_MOVIES)
        print(f"\n[INFO] Scraping details for {len(links)} movies...\n")
        for i, link in enumerate(links, 1):
            print(f"[{i}/{len(links)}] {link}")
            details = scrape_movie_details(driver, link)
            if details:
                movies.append(details)
    finally:
        driver.quit()

    if movies:
        save_to_csv(movies, OUTPUT_CSV)
    else:
        print("[WARNING] No movies scraped. Check selectors or network connection.")


if __name__ == "__main__":
    main()
