from django.contrib import admin
from .models import Team, Player, Fixture, NewsArticle


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'league', 'founded', 'stadium', 'wins', 'losses', 'draws')
    search_fields = ('name', 'league')
    list_filter = ('league',)


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('name', 'team', 'position', 'nationality', 'goals', 'assists', 'age')
    search_fields = ('name', 'nationality')
    list_filter = ('position', 'team')


@admin.register(Fixture)
class FixtureAdmin(admin.ModelAdmin):
    list_display = ('home_team', 'away_team', 'date', 'time', 'league', 'status', 'home_score', 'away_score')
    list_filter = ('status', 'league')
    search_fields = ('home_team__name', 'away_team__name', 'league')
    date_hierarchy = 'date'


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'published_at')
    search_fields = ('title', 'category')
    list_filter = ('category',)
