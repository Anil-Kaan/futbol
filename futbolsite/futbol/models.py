from django.db import models


class Stadium(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    capacity = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Team(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    total_value = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        help_text="Takımın toplam piyasa değeri"
    )
    
    description = models.TextField(help_text="Takım hakkında genel bilgi")
    stadium = models.ForeignKey(
        Stadium,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name


class Match(models.Model):
    week = models.PositiveIntegerField(help_text="Lig haftası (örn: 23)")
    match_date = models.DateTimeField()

    home_team = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name="home_matches"
    )
    away_team = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name="away_matches"
    )

    stadium = models.ForeignKey(
        Stadium,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    home_lineup = models.TextField(
        help_text="Ev sahibi muhtemel 11 (metin olarak)"
    )
    away_lineup = models.TextField(
        help_text="Deplasman muhtemel 11 (metin olarak)"
    )

    def __str__(self):
        return f"{self.home_team} vs {self.away_team} - Hafta {self.week}"
