# settings.py

# Spoof the User-Agent to avoid basic blocks
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"

# Obey robots.txt rules (set to False for aggressive crawling, True for polite)
ROBOTSTXT_OBEY = False

# Enable and configure the Item Pipeline (Uncomment and ensure it matches this)
ITEM_PIPELINES = {
    "enterprise_scraper.pipelines.EnterpriseScraperPipeline": 300,
}

# Auto-export settings (Creates a clean CSV file automatically)
FEEDS = {
    "books_database.csv": {
        "format": "csv",
        "encoding": "utf8",
        "overwrite": True,
    }
}
