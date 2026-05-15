from datetime import datetime, timedelta
from gittrend_cli.config import DURATION_OPTIONS

# Duration options imported from config are mapped to convenient names
day, week, month, year = DURATION_OPTIONS

def get_timedelta(duration):
    """Return a timedelta object for the given duration string."""
    if duration == day:
        return timedelta(days=1)
    elif duration == week:
        return timedelta(weeks=1)
    elif duration == month:
        return timedelta(days=30)
    elif duration == year:
        return timedelta(days=365)


def get_date_filter(duration):
    """Build a GitHub search filter for repositories created after the given duration."""
    if duration not in DURATION_OPTIONS:
        raise ValueError(f"Invalid duration. Options are: {', '.join(DURATION_OPTIONS)}")

    delta = get_timedelta(duration)
    date_filter = f"created:>{(datetime.now() - delta).strftime('%Y-%m-%d')}"
    return date_filter