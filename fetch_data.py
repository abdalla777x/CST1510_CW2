
import requests
import pandas as pd
from pathlib import Path

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}

RECORDS_KEY = None

KEEP = [
    "country",
    "continent",
    "cases",
    "deaths",
    "recovered",
    "tests",
    "population",
    "active"
]

MUST_HAVE = ["cases", "continent"]

def get_data(url, params):
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Error:", error)
        return None


def make_table(data, records_key):
    records = data[records_key] if records_key else data
    return pd.json_normalize(records)


def tidy_data(df):
    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df


def save_data(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print("Data saved successfully!")


if __name__ == "__main__":
    data = get_data(URL, PARAMS)

    if data is not None:
        table = make_table(data, RECORDS_KEY)
        tidy = tidy_data(table)

        print(tidy.head())

        raw_file = Path("DATA/raw.csv")
        save_data(tidy, raw_file)
