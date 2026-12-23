# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.2.0]
### Added
- Support for Python 3.14
- Support for Django 5.2 and 6.0

### Changed
- Moved the package metadata from `setup.py` to `pyproject.toml`

### Fixed
- `db_prefix` of a model is missing in generated migrations, so the table is created with the global prefix (#9)

### Removed
- Support for Python 3.9
- Support for Django 4.2, 5.0 and 5.1

## [1.1.0]
### Added
- Support for Python 3.11, 3.12 and 3.13
- Support for Django 5.0 and 5.1
- pre-commit configuration

### Removed
- Support for Python 3.7 and 3.8
- Support for Django 3.2, 4.0 and 4.1

## [1.0.1]
### Changed
- Updated pypi classifiers

## [1.0.0]
### Added
- Initial Release

[Unreleased]: https://github.com/anexia/django-model-prefix/compare/1.2.0...HEAD
[1.2.0]: https://pypi.org/project/django-model-prefix/1.2.0/
[1.1.0]: https://pypi.org/project/django-model-prefix/1.1.0/
[1.0.1]: https://pypi.org/project/django-model-prefix/1.0.1/
[1.0.0]: https://pypi.org/project/django-model-prefix/1.0.0/
