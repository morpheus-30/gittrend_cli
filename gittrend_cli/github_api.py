import requests
from datetime import datetime,timedelta
from gittrend_cli.config import *
from gittrend_cli.utils import get_date_filter
import json

def restructure_data(data):
    if 'items' not in data:
        raise Exception("Unexpected API response structure: 'items' key not found.")
    
    items = []
    for item in data['items']:
        if 'full_name' not in item or 'html_url' not in item or 'stargazers_count' not in item or 'language' not in item or 'forks_count' not in item or 'description' not in item:
            raise Exception("Unexpected API response structure: Missing required keys in one of the items.")
        else:
            items.append({
                'name': item['full_name'],
                'url': item['html_url'],
                'stargazers_count': item['stargazers_count'],
                'language': item['language'],
                'forks_count': item['forks_count'],
                'description': item['description']
            })
    
    return items


def fetch_trending_repos(duration, limit):

    url = GITHUB_API_URL
    print(get_date_filter(duration))
    params = {
        'q': get_date_filter(duration),
        'sort': 'stars',
        'order': 'desc',
        'per_page': limit
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        items = restructure_data(response.json())
        return items
    else:
        raise Exception(f"GitHub API returned status code {response.status_code}: {response.text}")

if __name__ == '__main__':
    try:
        repos = fetch_trending_repos(DEFAULT_DURATION, DEFAULT_LIMIT)
    except Exception as e:
        print(f"An error occurred: {e}")