"""Purge data management command for Eve Universe."""

import logging

from typing_extensions import override

from django.core.management.base import BaseCommand
from django.db import transaction

from eveuniverse.models.base import EveUniverseBaseModel

from . import get_input

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    """Purge all app data from the database."""

    help = (
        "Removes all app-related data from the database. "
        "Run this command before zero migrations, "
        "which would otherwise fail due to FK constraints."
    )

    def _purge_all_data(self):
        """updates all SDE models from ESI and provides progress output"""
        with transaction.atomic():
            for model_class in EveUniverseBaseModel.all_models():
                self.stdout.write(
                    f"Deleting {model_class.objects.count():,} objects from {model_class.__name__}"
                )
                model_class.objects.all().delete()

    @override
    def handle(self, *args, **options):
        self.stdout.write(
            "This command will delete all app related data in the database. "
            "This can not be undone. Note that this can disrupt other apps "
            "that relate to this data. Use with caution."
        )
        user_input = get_input("Are you sure you want to proceed? (y/N)?")
        if user_input.lower() == "y":
            self.stdout.write("Starting data purge. Please stand by.")
            self._purge_all_data()
            self.stdout.write(self.style.SUCCESS("Purge complete!"))
        else:
            self.stdout.write(self.style.WARNING("Aborted"))
