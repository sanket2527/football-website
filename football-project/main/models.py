from django.db import models
from django.urls import reverse


class Team(models.Model):
    name = models.CharField(max_length=100)
    league = models.CharField(max_length=100)
    founded = models.PositiveIntegerField()
    stadium = models.CharField(max_length=100)
    wins = models.PositiveIntegerField(default=0)
    losses = models.PositiveIntegerField(default=0)
    draws = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('team_detail', args=[self.pk])

    class Meta:
        ordering = ['name']


class Player(models.Model):
    POSITION_CHOICES = [
        ('GK', 'Goalkeeper'),
        ('DEF', 'Defender'),
        ('MID', 'Midfielder'),
        ('FWD', 'Forward'),
    ]

    name = models.CharField(max_length=100)
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True, blank=True, related_name='players')
    position = models.CharField(max_length=3, choices=POSITION_CHOICES)
    nationality = models.CharField(max_length=100)
    goals = models.PositiveIntegerField(default=0)
    assists = models.PositiveIntegerField(default=0)
    age = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('player_detail', args=[self.pk])

    class Meta:
        ordering = ['-goals']


class Fixture(models.Model):
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('live', 'Live'),
        ('finished', 'Finished'),
    ]

    home_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='home_fixtures')
    away_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='away_fixtures')
    date = models.DateField()
    time = models.TimeField()
    stadium = models.CharField(max_length=100)
    league = models.CharField(max_length=100)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='scheduled')
    home_score = models.PositiveIntegerField(null=True, blank=True)
    away_score = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.home_team} vs {self.away_team} — {self.date}"

    class Meta:
        ordering = ['date', 'time']


class NewsArticle(models.Model):
    title = models.CharField(max_length=200)
    summary = models.TextField()
    content = models.TextField(blank=True)
    published_at = models.DateTimeField(auto_now_add=True)
    category = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('news_detail', args=[self.pk])

    class Meta:
        ordering = ['-published_at']
