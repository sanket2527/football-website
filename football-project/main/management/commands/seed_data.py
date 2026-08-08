"""
Management command to populate the database with sample data.
Run: python manage.py seed_data
"""

from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import date, time, timedelta
from main.models import Team, Player, Fixture, NewsArticle


class Command(BaseCommand):
    help = 'Seeds the database with sample football data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding data...')

        # Clear existing data
        Fixture.objects.all().delete()
        Player.objects.all().delete()
        Team.objects.all().delete()
        NewsArticle.objects.all().delete()

        # --- Teams ---
        man_utd = Team.objects.create(name='Manchester United', league='Premier League', founded=1878, stadium='Old Trafford', wins=18, draws=5, losses=4)
        chelsea = Team.objects.create(name='Chelsea', league='Premier League', founded=1905, stadium='Stamford Bridge', wins=15, draws=6, losses=6)
        arsenal = Team.objects.create(name='Arsenal', league='Premier League', founded=1886, stadium='Emirates Stadium', wins=20, draws=4, losses=3)
        man_city = Team.objects.create(name='Manchester City', league='Premier League', founded=1880, stadium='Etihad Stadium', wins=22, draws=3, losses=2)
        real_madrid = Team.objects.create(name='Real Madrid', league='La Liga', founded=1902, stadium='Santiago Bernabéu', wins=21, draws=4, losses=2)
        barcelona = Team.objects.create(name='FC Barcelona', league='La Liga', founded=1899, stadium='Spotify Camp Nou', wins=19, draws=5, losses=3)
        juventus = Team.objects.create(name='Juventus', league='Serie A', founded=1897, stadium='Allianz Stadium', wins=16, draws=6, losses=5)
        inter_milan = Team.objects.create(name='Inter Milan', league='Serie A', founded=1908, stadium='San Siro', wins=17, draws=5, losses=5)

        # --- Players ---
        Player.objects.create(name='Marcus Rashford', team=man_utd, position='FWD', nationality='English', goals=15, assists=8, age=26)
        Player.objects.create(name='Bruno Fernandes', team=man_utd, position='MID', nationality='Portuguese', goals=12, assists=14, age=29)
        Player.objects.create(name='Cole Palmer', team=chelsea, position='MID', nationality='English', goals=22, assists=11, age=22)
        Player.objects.create(name='Bukayo Saka', team=arsenal, position='MID', nationality='English', goals=18, assists=13, age=22)
        Player.objects.create(name='Erling Haaland', team=man_city, position='FWD', nationality='Norwegian', goals=33, assists=5, age=23)
        Player.objects.create(name='Vinicius Jr', team=real_madrid, position='FWD', nationality='Brazilian', goals=24, assists=10, age=23)
        Player.objects.create(name='Lamine Yamal', team=barcelona, position='FWD', nationality='Spanish', goals=17, assists=15, age=17)
        Player.objects.create(name='Dusan Vlahovic', team=juventus, position='FWD', nationality='Serbian', goals=19, assists=4, age=24)
        Player.objects.create(name='Lautaro Martínez', team=inter_milan, position='FWD', nationality='Argentinian', goals=23, assists=7, age=26)
        Player.objects.create(name='Rodri', team=man_city, position='MID', nationality='Spanish', goals=6, assists=9, age=27)

        # --- Fixtures ---
        today = date.today()
        # Live
        Fixture.objects.create(home_team=arsenal, away_team=man_city, date=today, time=time(15, 0), stadium='Emirates Stadium', league='Premier League', status='live', home_score=2, away_score=1)
        # Upcoming
        Fixture.objects.create(home_team=real_madrid, away_team=barcelona, date=today + timedelta(days=2), time=time(21, 0), stadium='Santiago Bernabéu', league='La Liga', status='scheduled')
        Fixture.objects.create(home_team=man_utd, away_team=chelsea, date=today + timedelta(days=4), time=time(17, 30), stadium='Old Trafford', league='Premier League', status='scheduled')
        Fixture.objects.create(home_team=juventus, away_team=inter_milan, date=today + timedelta(days=6), time=time(20, 0), stadium='Allianz Stadium', league='Serie A', status='scheduled')
        Fixture.objects.create(home_team=man_city, away_team=man_utd, date=today + timedelta(days=9), time=time(16, 0), stadium='Etihad Stadium', league='Premier League', status='scheduled')
        # Finished
        Fixture.objects.create(home_team=chelsea, away_team=arsenal, date=today - timedelta(days=3), time=time(15, 0), stadium='Stamford Bridge', league='Premier League', status='finished', home_score=1, away_score=3)
        Fixture.objects.create(home_team=barcelona, away_team=real_madrid, date=today - timedelta(days=7), time=time(21, 0), stadium='Spotify Camp Nou', league='La Liga', status='finished', home_score=2, away_score=2)

        # --- News ---
        NewsArticle.objects.create(title='Haaland breaks Premier League scoring record', summary='Erling Haaland has now surpassed the all-time Premier League single-season goals record with his 33rd strike of the campaign.', category='Transfer')
        NewsArticle.objects.create(title='El Clásico Preview: Madrid vs Barcelona', summary='All eyes are on the Santiago Bernabéu as the two giants of Spanish football gear up for the most anticipated fixture of the year.', category='Preview')
        NewsArticle.objects.create(title='Champions League quarter-final draw confirmed', summary='UEFA has confirmed the draw for the Champions League quarter-finals, setting up some mouth-watering ties across Europe.', category='Champions League')
        NewsArticle.objects.create(title='Saka signs new long-term Arsenal deal', summary='Bukayo Saka has committed his future to Arsenal by signing a new five-year contract, ending transfer speculation.', category='Transfer')
        NewsArticle.objects.create(title='Premier League injury update: Gameweek 32', summary='A round-up of the latest injury news from across the Premier League ahead of this weekend\'s fixtures.', category='Injuries')

        self.stdout.write(self.style.SUCCESS('✅ Sample data seeded successfully!'))
        self.stdout.write(f'  Teams: {Team.objects.count()}')
        self.stdout.write(f'  Players: {Player.objects.count()}')
        self.stdout.write(f'  Fixtures: {Fixture.objects.count()}')
        self.stdout.write(f'  News: {NewsArticle.objects.count()}')
