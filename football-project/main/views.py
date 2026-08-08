from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Team, Player, Fixture, NewsArticle
from .football_api import get_matches, get_standings, get_competition_scorers, FREE_COMPETITIONS


def home(request):
    api_data = get_matches()
    top_players = Player.objects.select_related('team').order_by('-goals')[:5]
    latest_news = NewsArticle.objects.all()[:3]
    context = {
        'api_live':      api_data['live'],
        'api_scheduled': api_data['scheduled'][:8],
        'api_finished':  api_data['finished'][:5],
        'api_error':     api_data['error'],
        'top_players':   top_players,
        'latest_news':   latest_news,
    }
    return render(request, 'index.html', context)


def teams(request):
    league_filter = request.GET.get('league', '')
    search = request.GET.get('q', '').strip()
    teams_qs = Team.objects.all()
    if league_filter:
        teams_qs = teams_qs.filter(league__icontains=league_filter)
    if search:
        teams_qs = teams_qs.filter(name__icontains=search)
    leagues = Team.objects.values_list('league', flat=True).distinct().order_by('league')
    return render(request, 'teams.html', {
        'teams': teams_qs, 'leagues': leagues,
        'selected_league': league_filter, 'search': search,
    })


def team_detail(request, team_id):
    team = get_object_or_404(Team, pk=team_id)
    players = team.players.all().order_by('-goals')
    fixtures = Fixture.objects.filter(
        Q(home_team=team) | Q(away_team=team)
    ).select_related('home_team', 'away_team').order_by('date')
    return render(request, 'team_detail.html', {
        'team': team, 'players': players, 'fixtures': fixtures,
    })


def players(request):
    position_filter = request.GET.get('position', '')
    search = request.GET.get('q', '').strip()
    players_qs = Player.objects.select_related('team').order_by('-goals')
    if position_filter:
        players_qs = players_qs.filter(position=position_filter)
    if search:
        players_qs = players_qs.filter(name__icontains=search)
    paginator = Paginator(players_qs, 12)
    page_obj = paginator.get_page(request.GET.get('page', 1))
    return render(request, 'players.html', {
        'page_obj': page_obj, 'position_filter': position_filter, 'search': search,
    })


def player_detail(request, player_id):
    player = get_object_or_404(Player, pk=player_id)
    # Other players in same team
    teammates = Player.objects.filter(team=player.team).exclude(pk=player_id).order_by('-goals')[:5] if player.team else []
    team_fixtures = Fixture.objects.filter(
        Q(home_team=player.team) | Q(away_team=player.team)
    ).select_related('home_team', 'away_team').order_by('date')[:6] if player.team else []
    return render(request, 'player_detail.html', {
        'player': player, 'teammates': teammates, 'team_fixtures': team_fixtures,
    })


def fixtures(request):
    comp_code = request.GET.get('comp', '').upper()
    valid_comp = comp_code if comp_code in FREE_COMPETITIONS else None
    api_data = get_matches(competition_code=valid_comp)
    return render(request, 'fixtures.html', {
        'api_live':      api_data['live'],
        'api_scheduled': api_data['scheduled'],
        'api_finished':  api_data['finished'],
        'api_error':     api_data['error'],
        'competitions':  FREE_COMPETITIONS,
        'selected_comp': valid_comp or '',
        'comp_name':     api_data['competition_name'],
    })


def standings(request):
    comp_code = request.GET.get('comp', 'PL').upper()
    if comp_code not in FREE_COMPETITIONS:
        comp_code = 'PL'
    table = get_standings(comp_code)
    scorers = get_competition_scorers(comp_code, limit=10)
    return render(request, 'standings.html', {
        'table': table, 'scorers': scorers,
        'competitions': FREE_COMPETITIONS,
        'selected_comp': comp_code,
        'comp_name': FREE_COMPETITIONS.get(comp_code, ''),
    })


def news(request):
    category_filter = request.GET.get('cat', '').strip()
    articles_qs = NewsArticle.objects.all()
    if category_filter:
        articles_qs = articles_qs.filter(category__icontains=category_filter)
    categories = NewsArticle.objects.values_list('category', flat=True).exclude(category='').distinct()
    paginator = Paginator(articles_qs, 9)
    page_obj = paginator.get_page(request.GET.get('page', 1))
    return render(request, 'news.html', {
        'page_obj': page_obj, 'categories': categories, 'selected_cat': category_filter,
    })


def news_detail(request, article_id):
    article = get_object_or_404(NewsArticle, pk=article_id)
    related = NewsArticle.objects.exclude(pk=article_id).filter(
        category=article.category
    )[:3] if article.category else NewsArticle.objects.exclude(pk=article_id)[:3]
    return render(request, 'news_detail.html', {
        'article': article, 'related': related,
    })


def home(request):
    api_data = get_matches()
    top_players = Player.objects.select_related('team').order_by('-goals')[:5]
    latest_news = NewsArticle.objects.all()[:3]
    context = {
        'api_live':      api_data['live'],
        'api_scheduled': api_data['scheduled'][:8],
        'api_finished':  api_data['finished'][:5],
        'api_error':     api_data['error'],
        'top_players':   top_players,
        'latest_news':   latest_news,
    }
    return render(request, 'index.html', context)


def teams(request):
    league_filter = request.GET.get('league', '')
    search = request.GET.get('q', '').strip()

    teams_qs = Team.objects.all()
    if league_filter:
        teams_qs = teams_qs.filter(league__icontains=league_filter)
    if search:
        teams_qs = teams_qs.filter(name__icontains=search)

    leagues = Team.objects.values_list('league', flat=True).distinct().order_by('league')

    context = {
        'teams': teams_qs,
        'leagues': leagues,
        'selected_league': league_filter,
        'search': search,
    }
    return render(request, 'teams.html', context)


def team_detail(request, team_id):
    team = get_object_or_404(Team, pk=team_id)
    players = team.players.all().order_by('-goals')
    from django.db.models import Q
    fixtures = Fixture.objects.filter(
        Q(home_team=team) | Q(away_team=team)
    ).select_related('home_team', 'away_team').order_by('date')
    context = {
        'team': team,
        'players': players,
        'fixtures': fixtures,
    }
    return render(request, 'team_detail.html', context)


def players(request):
    position_filter = request.GET.get('position', '')
    search = request.GET.get('q', '').strip()

    players_qs = Player.objects.select_related('team').order_by('-goals')
    if position_filter:
        players_qs = players_qs.filter(position=position_filter)
    if search:
        players_qs = players_qs.filter(name__icontains=search)

    # Paginate — 12 per page
    paginator = Paginator(players_qs, 12)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'position_filter': position_filter,
        'search': search,
    }
    return render(request, 'players.html', context)


def fixtures(request):
    comp_code = request.GET.get('comp', '').upper()
    valid_comp = comp_code if comp_code in FREE_COMPETITIONS else None

    api_data = get_matches(competition_code=valid_comp)

    context = {
        'api_live':       api_data['live'],
        'api_scheduled':  api_data['scheduled'],
        'api_finished':   api_data['finished'],
        'api_error':      api_data['error'],
        'competitions':   FREE_COMPETITIONS,
        'selected_comp':  valid_comp or '',
        'comp_name':      api_data['competition_name'],
    }
    return render(request, 'fixtures.html', context)


def standings(request):
    comp_code = request.GET.get('comp', 'PL').upper()
    if comp_code not in FREE_COMPETITIONS:
        comp_code = 'PL'

    table = get_standings(comp_code)
    scorers = get_competition_scorers(comp_code, limit=10)

    context = {
        'table': table,
        'scorers': scorers,
        'competitions': FREE_COMPETITIONS,
        'selected_comp': comp_code,
        'comp_name': FREE_COMPETITIONS.get(comp_code, ''),
    }
    return render(request, 'standings.html', context)


def news(request):
    category_filter = request.GET.get('cat', '').strip()
    articles_qs = NewsArticle.objects.all()
    if category_filter:
        articles_qs = articles_qs.filter(category__icontains=category_filter)

    categories = NewsArticle.objects.values_list('category', flat=True).exclude(category='').distinct()

    paginator = Paginator(articles_qs, 9)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'categories': categories,
        'selected_cat': category_filter,
    }
    return render(request, 'news.html', context)
