import requests
import pandas as pd
from datetime import datetime
from pathlib import Path

# palavras-chave do nicho
KEYWORDS = [
    "drenagem linfática",
    "pós-operatório cirurgia plástica",
    "curso drenagem linfática",
    "curso pós-operatório estética",
    "tratamento pós-lipo"
]

DATA_PATH = Path("data/ads")
DATA_PATH.mkdir(parents=True, exist_ok=True)


def collect_ads():

    ads_data = []

    for keyword in KEYWORDS:

        print(f"Buscando dados para: {keyword}")

        url = "https://duckduckgo.com/html/"
        params = {"q": keyword}

        response = requests.get(url, params=params)

        if response.status_code == 200:

            ads_data.append({
                "keyword": keyword,
                "timestamp": datetime.now(),
                "status": "success",
                "html_size": len(response.text)
            })

        else:

            ads_data.append({
                "keyword": keyword,
                "timestamp": datetime.now(),
                "status": "failed",
                "html_size": 0
            })

    df = pd.DataFrame(ads_data)

    return df


if __name__ == "__main__":

    df_ads = collect_ads()

    print("\nDados coletados:")
    print(df_ads)

    output_file = DATA_PATH / "ads_raw.csv"

    df_ads.to_csv(output_file, index=False)

    print(f"\nArquivo salvo em: {output_file}")