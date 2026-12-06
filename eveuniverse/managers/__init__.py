"""Custom managers for Eve Universe models."""

from .entities import EveEntityManager
from .sde import (
    EveIndustryActivityDurationManager,
    EveIndustryActivityMaterialManager,
    EveIndustryActivityProductManager,
    EveIndustryActivitySkillManager,
    EveTypeMaterialManager,
)
from .universe import (
    EveAsteroidBeltManager,
    EveMarketPriceManager,
    EveMoonManager,
    EvePlanetManager,
    EveStargateManager,
    EveTypeManager,
    EveUniverseEntityModelManager,
)

__all__ = [
    "EveAsteroidBeltManager",
    "EveEntityManager",
    "EveIndustryActivityDurationManager",
    "EveIndustryActivityMaterialManager",
    "EveIndustryActivityProductManager",
    "EveIndustryActivitySkillManager",
    "EveMarketPriceManager",
    "EveMoonManager",
    "EvePlanetManager",
    "EveStargateManager",
    "EveTypeManager",
    "EveTypeMaterialManager",
    "EveUniverseEntityModelManager",
]
