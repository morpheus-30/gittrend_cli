# GitTrend CLI

A small Python command-line tool for finding recently created GitHub repositories with the most stars. Results are shown in a Rich table with repository names, links, stars, language, forks, and descriptions.

# Project URL
[https://roadmap.sh/projects/github-trending-cli](https://roadmap.sh/projects/github-trending-cli)

## Features

- Fetches repositories from the GitHub Search API
- Filters repositories by creation date
- Sorts results by stars in descending order
- Displays output as a formatted terminal table
- Supports configurable duration and result limit

## Requirements

- Python 3.8+
- `click`
- `requests`
- `rich`

## Installation

Clone the project and move into the repository:

```bash
git clone <repo-url>
cd gittrend_cli
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install click requests rich
```

## Usage

Run the CLI with Python:

```bash
python -m gittrend_cli.main
```

By default, the tool fetches 10 repositories created in the last week.

### Options

```bash
python -m gittrend_cli.main --duration week --limit 10
```

| Option | Description | Default |
| --- | --- | --- |
| `--duration` | Time window for newly created repositories. Accepted values: `day`, `week`, `month`, `year`. | `week` |
| `--limit` | Number of repositories to fetch. | `10` |

### Examples

Fetch 5 repositories created in the last day:

```bash
python -m gittrend_cli.main --duration day --limit 5
```

Fetch 20 repositories created in the last month:

```bash
python -m gittrend_cli.main --duration month --limit 20
```

## Project Structure

```text
gittrend_cli/
├── config.py       # API URL and default settings
├── formatter.py    # Rich terminal table rendering
├── github_api.py   # GitHub API request and response parsing
├── main.py         # Click CLI entry point
└── utils.py        # Date filter helpers
```

## Notes

This project uses GitHub's public Search API without authentication. If you run the command many times in a short period, GitHub may apply rate limits.

## License

Add a license before publishing or distributing this project.
