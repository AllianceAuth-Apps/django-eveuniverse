"""script for testing client with live requests to ESI

Run this script directly. Make sure to also set the environment variable
DJANGO_PROJECT_PATH and DJANGO_SETTINGS_MODULE to match your setup:

You can see the result in your main log file of your Django installation.

Example:
export DJANGO_PROJECT_PATH="/home/erik997/dev/python/aa/aa-dev-3/myauth"
export DJANGO_SETTINGS_MODULE="myauth.settings.local"

"""

# start django project
import os
import sys

if "DJANGO_PROJECT_PATH" not in os.environ:
    print("DJANGO_PROJECT_PATH is not set")
    sys.exit(1)

if "DJANGO_SETTINGS_MODULE" not in os.environ:
    print("DJANGO_SETTINGS_MODULE is not set")
    sys.exit(1)

sys.path.insert(0, os.environ["DJANGO_PROJECT_PATH"])
import django

django.setup()

# normal imports
import logging  # noqa: E402

from django.core.cache import cache  # noqa: E402

from eveuniverse.models import EveStation  # noqa: E402

cache.clear()
logger = logging.getLogger(__name__)


def main():
    # EveType.objects.update_or_create_esi(603)
    # EveType.objects.update_or_create_esi(608)
    EveStation.objects.update_or_create_esi(id=60015068)

    # EveBloodline.objects.load_esi()


if __name__ == "__main__":
    print("Script started...")
    main()
    print("DONE")
