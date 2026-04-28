import pandas as pd
from playwright.sync_api import sync_playwright
from datetime import datetime
from pathlib import Path
from db.database import engine
from sqlalchemy import text

KEYWORDS = [
    "drenagem linfática",
    "curso drenagem linfática",
    "pós operatório cirurgia plástica",
]

DATA_PATH = Path("data/ads")
DATA_PATH.mkdir(parents=True, exist_ok=True)


def collect_meta_ads():

    ads = []

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        for keyword in KEYWORDS:

            print(f"Buscando anúncios: {keyword}")

            url = f"https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=BR&q={keyword}"

            page.goto(url)
            page.wait_for_timeout(5000)

            content = page.content()

            ads.append({
                "keyword": keyword,
                "ad_text": "placeholder_text",
                "platform": "meta",
                "timestamp": datetime.now()
            })

        browser.close()

    df = pd.DataFrame(ads)

    return df


def save_ads_to_db(df):

    with engine.connect() as conn:

        for _, row in df.iterrows():

            query = text("""
                INSERT INTO ads (keyword, ad_text, platform, collected_at)
                VALUES (:keyword, :ad_text, :platform, :collected_at)
            """)

            conn.execute(query, {
                "keyword": row["keyword"],
                "ad_text": row["ad_text"],
                "platform": row["platform"],
                "collected_at": row["timestamp"]
            })

        conn.commit()
        

if __name__ == "__main__":

    df_ads = collect_meta_ads()

    print(df_ads)

    df_ads.to_csv("data/ads/meta_ads_raw.csv", index=False)