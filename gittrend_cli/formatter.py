from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

def display_repos(repos):
    console = Console()
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Serial No.", style="dim", width=12)
    table.add_column("Name", min_width=20)
    table.add_column("Stars", justify="right")
    table.add_column("Language", justify="center")
    table.add_column("Forks", justify="right")
    table.add_column("Description", min_width=40)

    for idx, repo in enumerate(repos, start=1):
        name_with_link = Text(repo['name'], style="bold blue", justify="left")
        name_with_link.stylize(f"link {repo['url']}")
        table.add_row(str(idx), name_with_link, str(repo['stargazers_count']), repo['language'] or "N/A", str(repo['forks_count']), repo['description'] or "No description")

    console.print(Panel(table, title="Trending GitHub Repositories", border_style="green"))