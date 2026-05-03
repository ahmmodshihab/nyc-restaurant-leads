from playwright.sync_api import sync_playwright
import pandas as pd
import re
import time

def clean_text(text):
    if not text:
        return ""
    text = re.sub(r'[^\x00-\x7F]+', '', text)
    text = text.strip()
    return text

def scrape_google_maps(search_query, max_results=50):
    
    businesses = []
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        search_url = f"https://www.google.com/maps/search/{search_query.replace(' ', '+')}?hl=en"
        page.goto(search_url)
        time.sleep(5)
        
        try:
            page.wait_for_selector('div[role="feed"]', timeout=15000)
        except:
            time.sleep(5)
        
        processed_names = set()
        last_count = 0
        no_new_count = 0
        
        while len(businesses) < max_results:
            
            listings = page.locator('div[role="feed"] a[href*="/maps/place/"]').all()
            print(f"showing: {len(listings)} listings")
            
            for listing in listings[last_count:]:
                try:
                    listing.click()
                    time.sleep(3)
                    
                    # Name
                    try:
                        name = page.locator('h1.DUwDvf').text_content(timeout=5000) or ""
                        if not name:
                            name = page.locator('h1').first.text_content(timeout=5000) or ""
                    except:
                        name = ""
                    
                    name = clean_text(name)
                    
                    if not name or name in processed_names:
                        continue
                    
                    processed_names.add(name)
                    
                    # Rating
                    try:
                        rating = page.locator('div.F7nice span').first.text_content(timeout=3000) or ""
                        rating = clean_text(rating)
                    except:
                        rating = ""
                    
                    # Address
                    try:
                        address = page.locator('[data-item-id="address"]').text_content(timeout=3000) or ""
                        address = clean_text(address)
                    except:
                        address = ""
                    
                    # Phone
                    try:
                        phone = page.locator('[data-item-id^="phone:tel"]').text_content(timeout=3000) or ""
                        phone = re.sub(r'[^\d\s\+\-\(\)]', '', phone).strip()
                    except:
                        phone = ""
                    
                    # Website
                    try:
                        website = page.locator('a[data-item-id="authority"]').get_attribute("href", timeout=3000) or ""
                    except:
                        website = ""
                    
                    businesses.append({
                        "name": name,
                        "rating": rating,
                        "address": address,
                        "phone": phone,
                        "website": website
                    })
                    
                    print(f" {len(businesses)}: {name}")
                    
                    if len(businesses) >= max_results:
                        break
                        
                except Exception as e:
                    continue
            
            last_count = len(listings)
            
            # Scroll
            for _ in range(5):
                page.mouse.wheel(0, 3000)
                time.sleep(1)
            time.sleep(3)
            
            # নতুন results check
            new_count = page.locator('div[role="feed"] a[href*="/maps/place/"]').count()
            if new_count == last_count:
                no_new_count += 1
                if no_new_count >= 6:
                    print("no new results found")
                    break
            else:
                no_new_count = 0
        
        browser.close()
    
    return businesses

# ৫টা এলাকা থেকে data আনবে
queries = [
    "restaurants in Manhattan New York",
    "restaurants in Brooklyn New York",
    "restaurants in Queens New York",
    "restaurants in Bronx New York",
    "restaurants in Staten Island New York"
]

all_results = []
processed_global = set()

for query in queries:
    print(f"\n Searching: {query}")
    results = scrape_google_maps(query, max_results=50)
    
    # Global duplicate check
    for r in results:
        if r["name"] not in processed_global:
            processed_global.add(r["name"])
            all_results.append(r)
    
    print(f"Total so far: {len(all_results)}")
    time.sleep(3)

# Save
if all_results:
    df = pd.DataFrame(all_results)
    df.to_csv("output/nyc_restaurants2.csv", index=False)
    print(f"\n Done! {len(df)} restaurants saved.")
else:
    print("no data found.")