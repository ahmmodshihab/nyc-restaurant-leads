# 🍽️ NYC Restaurant Lead Generation — Google Maps Scraper

Scrapes restaurant business data from **Google Maps** across 
all 5 NYC boroughs using Python and Playwright.

## Data extracted

| Column | Description |
|---|---|
| `name` | Restaurant name |
| `rating` | Google Maps rating |
| `address` | Full address with ZIP code |
| `phone` | Contact phone number |
| `website` | Official website URL |

## Coverage

Scraped across 5 boroughs:
- Manhattan
- Brooklyn
- Queens
- Bronx
- Staten Island

## Tech used

- **Python** — core language
- **Playwright** — browser automation for dynamic content
- **Pandas** — data cleaning, duplicate removal, CSV export
- **Regex** — special character cleaning

## How it works

1. Playwright opens Google Maps for each borough search
2. Auto-scrolls to load all available listings
3. Clicks each listing to extract full business details
4. Removes duplicates across all boroughs
5. Exports clean CSV — ready for outreach or analysis

## Output sample

```
name, rating, address, phone, website
Gramercy Tavern, 4.6, 42 E 20th St New York NY 10003, +1 212-477-0777, gramercytavern.com
Marea, 4.5, 240 Central Park S New York NY 10019, +1 212-582-5100, marearestaurant.com
La Grande Boucherie, 4.6, 145 W 53rd St New York NY 10019, +1 212-510-7714, boucherieus.com
```

## 📸 Screenshots

![Output](sample/output.png)


## Setup & run

```bash
git clone https://github.com/ahmmodshihab/nyc-restaurant-leads.git
cd nyc-restaurant-leads
pip install -r requirements.txt
playwright install chromium
python main.py
```

## Files

```
nyc-restaurant-leads/
├── main.py                  # main scraper
├── requirements.txt         # dependencies
├── output/
│   └── nyc_restaurants.csv  # final output
└── README.md
```

---
*Built for portfolio and lead generation demonstration purposes.*