"""Admin site for Eve Universe."""

from typing_extensions import override

from django.contrib import admin

from .models import (
    EveCategory,
    EveConstellation,
    EveGroup,
    EveMoon,
    EvePlanet,
    EveRegion,
    EveSolarSystem,
    EveType,
)


class EveUniverseEntityModelAdmin(admin.ModelAdmin):
    """Base admin for read-only Eve Universe models."""

    @override
    def has_module_permission(self, request):
        return False

    @override
    def has_delete_permission(self, request, obj=None):
        return False

    @override
    def has_change_permission(self, request, obj=None):
        return False

    @override
    def has_add_permission(self, request):
        return False

    ordering = ["name"]
    search_fields = ["name"]


@admin.register(EveCategory)
class EveCategoryAdmin(EveUniverseEntityModelAdmin):
    """Admin for EveCategory."""


@admin.register(EveConstellation)
class EveConstellationAdmin(EveUniverseEntityModelAdmin):
    """Admin for EveConstellation."""


@admin.register(EveGroup)
class EveGroupAdmin(EveUniverseEntityModelAdmin):
    """Admin for EveGroup."""


@admin.register(EveMoon)
class EveMoonAdmin(EveUniverseEntityModelAdmin):
    """Admin for EveMoon."""


@admin.register(EveRegion)
class EveRegionAdmin(EveUniverseEntityModelAdmin):
    """Admin for EveRegion."""


@admin.register(EvePlanet)
class EvePlanetAdmin(EveUniverseEntityModelAdmin):
    """Admin for EvePlanet."""


@admin.register(EveSolarSystem)
class EveSolarSystemAdmin(EveUniverseEntityModelAdmin):
    """Admin for EveSolarSystem."""


@admin.register(EveType)
class EveTypeAdmin(EveUniverseEntityModelAdmin):
    """Admin for EveType."""
