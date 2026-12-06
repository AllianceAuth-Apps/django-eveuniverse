# Contributing to Eve Universe

Eve Universe welcomes every contribution!
If you are unsure whether your idea is a good fit, please do not hesitate to open an issue or ask one of the maintainers on Discord.

To make sure your pull request can pass our CI and gets accepted we kindly ask you to follow the instructions below:

## Development environment

To develop and test your change you will need a development environment on your local machine. There are many different options to choose from. But please make sure that you can run pre-commit checks and tox tests on your local machine.

The tests need a Redis server running locally on the default port 6379.

If you are on Windows or Linux you can use the [AA guide for setting up a dev environment](https://allianceauth.readthedocs.io/en/latest/development/dev_setup/aa-dev-setup-wsl-vsc-v2.html).

## Coding style

Our project follows the same coding style as the Django project: [Django Coding Style](https://docs.djangoproject.com/en/stable/internals/contributing/writing-code/coding-style/). We use [ruff](https://docs.astral.sh/ruff/) for formatting and linting, which runs as part of our [pre-commit](https://pre-commit.com/) checks. The ruff configuration is in `pyproject.toml`.

## Branching

We strongly recommend creating a new branch for every new feature or change you plan to be submitting as pull request. Please do not create pull requests from your master branch, as that may conflict with the master branch from the main repository.

## Tests

Please update existing or provide additional unit tests for your changes. Note that your pull request might fail if it reduces the current level of test coverage.

We are using [Python unittest](https://docs.python.org/3/library/unittest.html) with the Django `TestCase` class for all tests. In addition we are using the following 3rd party test tools:

- [pook](https://github.com/h2non/pook) - mocking HTTP requests to ESI
- [factory_boy](https://factoryboy.readthedocs.io/en/stable/) - creating test objects
- [tox](https://tox.wiki/en/latest/) - running the test suite
- [coverage](https://coverage.readthedocs.io/en/latest/) - measuring the test coverage

## Documentation

The documentation is in `docs/` and built with Sphinx. Please update it if your change affects how the library is installed or used.

## Creating the pull request

Before submitting the pull request we recommend to run these checks locally and make sure they pass.

```sh
pre-commit run --all-files
```

```sh
tox -e py312-django52-esi10
```

If you changed the documentation, also make sure it builds without warnings:

```sh
tox -e docs
```

Please feel free to create your pull request early and while you are still not finished developing to flag that you are working on a specific topic. Pull requests that are not yet ready to review should be marked as draft.

You can signal others that your pull request is ready for review by marking it as ready for review.
