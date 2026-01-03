from django.contrib import admin
from .models import Stadium, Team, Match


@admin.register(Stadium)
class StadiumAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "capacity")
    search_fields = ("name", "city")
    list_filter = ("city",)


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "total_value", "stadium")
    search_fields = ("name", "city")
    list_filter = ("city",)
    ordering = ("name",)

    fieldsets = (
        ("Takım Bilgileri", {
            "fields": ("name", "city", "stadium")
        }),
        ("Finansal Bilgi", {
            "fields": ("total_value",)
        }),
        ("Açıklama", {
            "fields": ("description",)
        }),
    )


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = (
        "week",
        "match_date",
        "home_team",
        "away_team",
        "stadium",
    )

    list_filter = ("week", "stadium")
    search_fields = (
        "home_team__name",
        "away_team__name",
    )

    ordering = ("week", "match_date")

    fieldsets = (
        ("Maç Bilgileri", {
            "fields": (
                "week",
                "match_date",
                "stadium",
            )
        }),
        ("Takımlar", {
            "fields": (
                "home_team",
                "away_team",
            )
        }),
        ("Muhtemel 11'ler", {
            "fields": (
                "home_lineup",
                "away_lineup",
            )
        }),
    )
