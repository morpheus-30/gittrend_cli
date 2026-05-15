import click
import requests
from datetime import datetime, timedelta
from gittrend_cli.github_api import fetch_trending_repos
from gittrend_cli.formatter import display_repos
from gittrend_cli.config import *

@click.command()
@click.option('--duration',default='week',help='Duration for which to fetch trending repos. Options: daily, weekly, monthly')
@click.option('--limit',default=10,help='Number of trending repos to fetch')
def main(duration,limit):
    try:
        repos = fetch_trending_repos(duration,limit)
        display_repos(repos)
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    main()

    