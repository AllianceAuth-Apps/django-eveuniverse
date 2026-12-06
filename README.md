<div align="center">

<h1>Eve Universe</h1>

[![release](https://img.shields.io/pypi/v/django-eveuniverse?label=release)](https://pypi.org/project/django-eveuniverse/)
[![python](https://img.shields.io/pypi/pyversions/django-eveuniverse)](https://pypi.org/project/django-eveuniverse/)
[![django](https://img.shields.io/pypi/djversions/django-eveuniverse?label=django)](https://pypi.org/project/django-eveuniverse/)
[![CI/CD](https://github.com/AllianceAuth-Apps/django-eveuniverse/actions/workflows/ci-cd.yaml/badge.svg)](https://github.com/AllianceAuth-Apps/django-eveuniverse/actions/workflows/ci-cd.yaml)
[![codecov](https://codecov.io/github/AllianceAuth-Apps/django-eveuniverse/graph/badge.svg?token=2SVaZlxMIb)](https://codecov.io/github/AllianceAuth-Apps/django-eveuniverse)
[![license](https://img.shields.io/badge/license-MIT-green)](https://github.com/AllianceAuth-Apps/django-eveuniverse#MIT-1-ov-file)
[![chat](https://img.shields.io/discord/790364535294132234)](https://discord.gg/zmh52wnfvM)

All EVE Online universe models for Django, loaded from ESI on demand.

**[Installation](https://django-eveuniverse.readthedocs.io/en/stable/operations.html#installation)** · **[Developer Guide](https://django-eveuniverse.readthedocs.io/en/stable/developer.html)** · **[API](https://django-eveuniverse.readthedocs.io/en/stable/api.html)** · **[Discord](https://discord.gg/zmh52wnfvM)**

</div>

## Features

- **Universe models**: Regions, solar systems, planets, types, groups and more as Django models, with all relationships
- **On-demand loading**: Objects are fetched from ESI the first time you need them – no SDE import upfront
- **Related objects**: Optionally load parents and children with an object, e.g. all types of a group, directly or as Celery tasks
- **Sections**: Choose which related data gets loaded, e.g. dogma attributes, planets or stargates
- **Preloading**: Management commands for loading common data sets ahead of time, like the map or ship types
- **ID resolution**: Resolve EVE IDs to names in bulk with the EveEntity model
- **Helpers**: Route finder between solar systems, image URLs for types and more
- **SDE extras**: Selected data not covered by ESI, e.g. type materials
- **Test tools**: Generate test data for the tests of your own apps

## Used by

Eve Universe powers many Alliance Auth apps, for example:

- [Member Audit](https://github.com/AllianceAuth-Apps/aa-memberaudit)
- [Structures](https://github.com/AllianceAuth-Apps/aa-structures)
- [Killtracker](https://github.com/AllianceAuth-Apps/aa-killtracker)
- [Moon Mining](https://github.com/AllianceAuth-Apps/aa-moonmining)
- [Blueprints](https://github.com/AllianceAuth-Apps/aa-blueprints)
- [Structure Timers](https://github.com/AllianceAuth-Apps/aa-structuretimers)
- [Standings Sync](https://github.com/AllianceAuth-Apps/aa-standingssync)
- [Standings Requests](https://github.com/AllianceAuth-Apps/aa-standingsrequests)

See [Alliance Auth Apps](https://apps.allianceauth.org/) for more.

## Support & Contribution

For bugs and feature requests, please open an [issue](https://github.com/AllianceAuth-Apps/django-eveuniverse/issues). For questions, join our [Discord](https://discord.gg/zmh52wnfvM) server.

Contributions are welcome! See [CONTRIBUTING](https://github.com/AllianceAuth-Apps/django-eveuniverse/blob/master/CONTRIBUTING.md), or discuss your idea on Discord first.

## Credits

"EVE", "EVE Online", "CCP", and all related logos and images are trademarks or registered trademarks of CCP hf.
