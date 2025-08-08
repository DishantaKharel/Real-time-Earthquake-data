import requests
from datetime import datetime, timedelta

def fetch_earthquake_data(days=1):
    start = (datetime.utcnow() - timedelta(days=days)).strftime("%Y-%m-%d")
    url = f"https://earthquake.usgs.gov/fdsnws/event/1/query"
    params = {
        "format":"geojson",
        "starttime":start
    }

    response = requests.get(url,params=params)
    return response.json()