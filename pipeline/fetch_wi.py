"""Fetch median home values for Wisconsin counties from the Census ACS 5-year API."""

import os
import sys

API_KEY_ENV = "CENSUS_DATA_API_KEY"   # one source of truth for the name (remember Friday's bug?)
BASE_URL = "https://api.census.gov/data"
YEAR = "2024"
STATE_FIPS = "55"

def load_config() -> dict:
    """Read settings from the environment; exit with a clear message if the key is missing."""

    api_key = os.environ.get(API_KEY_ENV)
    year = YEAR
    state_fips = STATE_FIPS

    if api_key is None or api_key == "":
        sys.exit(f"error: could not retrieve {API_KEY_ENV}. Set it in ~/.zshrc or check the Keychain entry.")
    
    config = {"api_key": api_key, "year": year, "state_fips": state_fips}

    return config

def fetch_acs(api_key: str, year: str, state_fips: str) -> list[list[str]]:
    """Call the ACS 5-year API and return the raw rows (header row first)."""
    ...
    fullUrl = BASE_URL + year + "acs/acs5" + "?get=NAME,B25077_001E,B25077_001M&for=county:*&in=state:55&key"


def main() -> None:
    config = load_config()
    print(f"Config loaded for year {config['year']}, state {config['state_fips']}")
    # rows = fetch_acs(config["api_key"], config["year"], config["state_fips"])
    # print(f"Got {len(rows)} rows")   # temporary, so you can see that fetch works


if __name__ == "__main__":
    main()