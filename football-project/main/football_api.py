"""
football_api.py
Wrapper around the football-data.org v4 API with in-memory caching
to avoid hitting rate limits on every page load.
"""

import requests
import time
from django.conf import settings

BASE_URL = 'https://api.football-data.org/v4'
CACHE_TTL = 60  # seconds

# Simple in-memory cache: { cache_key: (timestamp, data) }
_cache = {}

# Free-tier competitions
FREE_COMPETITIONS = {
    'PL':  'Premier League',
    'PD':  'La Liga',
    'BL1': 'Bundesliga',
    'SA':  'Serie A',
    'FL1': 'Ligue 1',
    'CL':  'Champions League',
    'DED': 'Eredivisie',
    'PPL': 'Primeira Liga',
    'ELC': 'Championship',
    'BSA': 'Brasileiro Série A',
}


def _get(endpoint, params=None):
    """Authenticated GET with caching. Returns parsed JSON or None on error."""
    cache_key = endpoint + str(sorted((params or {}).items()))
    now = time.time()

    if cache_key in _cache:
        ts, data = _cache[cache_key]
        if now - ts < CACHE_TTL:
            return data

    headers = {'X-Auth-Token': settings.FOOTBALL_API_KEY}
    try:
        response = requests.get(
            f'{BASE_URL}{endpoint}',
            headers=headers,
            params=params,
            timeout=8,
        )
        response.raise_for_status()
        data = response.json()
        _cache[cache_key] = (now, data)
        return data
    except requests.RequestException:
        # Return stale cache if available, else None
        if cache_key in _cache:
            return _cache[cache_key][1]
        return None


def _format_match(match):
    """Flatten a raw API match into a template-friendly dict."""
    score = match.get('score', {})
    full_time = score.get('fullTime', {})
    status = match.get('status', '')

    # Format UTC date nicely: "2026-08-08T14:30:00Z" → "08 Aug 2026 14:30"
    raw_date = match.get('utcDate', '')
    try:
        from datetime import datetime
        dt = datetime.strptime(raw_date, '%Y-%m-%dT%H:%M:%SZ')
        display_date = dt.strftime('%d %b %Y')
        display_time = dt.strftime('%H:%M')
    except Exception:
        display_date = raw_date[:10]
        display_time = raw_date[11:16]

    return {
        'id': match.get('id'),
        'competition': match.get('competition', {}).get('name', ''),
        'competition_code': match.get('competition', {}).get('code', ''),
        'competition_emblem': match.get('competition', {}).get('emblem', ''),
        'home_team': match.get('homeTeam', {}).get('name', 'TBD'),
        'home_short': match.get('homeTeam', {}).get('shortName', ''),
        'home_crest': match.get('homeTeam', {}).get('crest', ''),
        'away_team': match.get('awayTeam', {}).get('name', 'TBD'),
        'away_short': match.get('awayTeam', {}).get('shortName', ''),
        'away_crest': match.get('awayTeam', {}).get('crest', ''),
        'home_score': full_time.get('home'),
        'away_score': full_time.get('away'),
        'status': status,
        'utc_date': raw_date,
        'display_date': display_date,
        'display_time': display_time,
        'matchday': match.get('matchday'),
        'stage': match.get('stage', '').replace('_', ' ').title(),
        'area': match.get('area', {}).get('name', ''),
    }


def get_matches(competition_code=None):
    """
    Fetch matches. Optionally filter by competition code (e.g. 'PL').
    Returns dict: live, scheduled, finished, all, error, competition_name
    """
    if competition_code:
        data = _get(f'/competitions/{competition_code}/matches', {'status': 'SCHEDULED,IN_PLAY,PAUSED,FINISHED', 'limit': 20})
    else:
        data = _get('/matches')

    if not data:
        return {'live': [], 'scheduled': [], 'finished': [], 'all': [], 'error': True, 'competition_name': ''}

    raw_matches = data.get('matches', [])
    matches = [_format_match(m) for m in raw_matches]

    live      = [m for m in matches if m['status'] in ('IN_PLAY', 'PAUSED')]
    scheduled = [m for m in matches if m['status'] == 'SCHEDULED']
    finished  = [m for m in matches if m['status'] == 'FINISHED']

    comp_name = FREE_COMPETITIONS.get(competition_code, '') if competition_code else ''

    return {
        'live': live,
        'scheduled': scheduled,
        'finished': finished,
        'all': matches,
        'error': False,
        'competition_name': comp_name,
    }


def get_standings(competition_code):
    """
    Fetch league standings table for a competition.
    Returns list of standing rows or empty list on error.
    """
    data = _get(f'/competitions/{competition_code}/standings')
    if not data:
        return []

    standings_data = data.get('standings', [])
    # Usually index 0 is TOTAL, 1 is HOME, 2 is AWAY
    total = next((s for s in standings_data if s.get('type') == 'TOTAL'), None)
    if not total:
        return []

    rows = []
    for entry in total.get('table', []):
        rows.append({
            'position': entry.get('position'),
            'team': entry.get('team', {}).get('name', ''),
            'team_crest': entry.get('team', {}).get('crest', ''),
            'played': entry.get('playedGames', 0),
            'won': entry.get('won', 0),
            'draw': entry.get('draw', 0),
            'lost': entry.get('lost', 0),
            'gf': entry.get('goalsFor', 0),
            'ga': entry.get('goalsAgainst', 0),
            'gd': entry.get('goalDifference', 0),
            'points': entry.get('points', 0),
            'form': entry.get('form', ''),
        })
    return rows


def get_competition_scorers(competition_code, limit=10):
    """Top scorers for a competition."""
    data = _get(f'/competitions/{competition_code}/scorers', {'limit': limit})
    if not data:
        return []

    scorers = []
    for entry in data.get('scorers', []):
        p = entry.get('player', {})
        t = entry.get('team', {})
        scorers.append({
            'name': p.get('name', ''),
            'nationality': p.get('nationality', ''),
            'team': t.get('name', ''),
            'team_crest': t.get('crest', ''),
            'goals': entry.get('goals', 0),
            'assists': entry.get('assists') or 0,
            'penalties': entry.get('penalties') or 0,
        })
    return scorers
