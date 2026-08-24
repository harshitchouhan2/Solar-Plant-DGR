# Changelog

All notable changes to Solar Plant DGR will be documented in this file.

The format is based on Keep a Changelog and this project follows Semantic Versioning.

## [0.2.0] - 2026-08-25

### Added

* Added `Prepare_DGR` class for creating and preparing Solar Plant DGR Excel workbooks.
* Added workbook creation functionality.
* Added worksheet creation, deletion, renaming, and active-sheet management.
* Added existing workbook loading functionality.
* Added DGR workbook saving functionality with India Standard Time based filenames.
* Added worksheet existence validation.
* Added worksheet header validation.
* Added worksheet header retrieval.
* Added worksheet row-data retrieval.
* Added row freezing functionality for individual and all worksheets.
* Added direct cell access and value assignment.
* Added row append functionality.
* Added daily DGR data insertion functionality.
* Added formatted Excel header creation.
* Added first-time DGR workbook creation with configured worksheets and headers.
* Added support for additional header/data row updates.
* Added type hints across the `Prepare_DGR` class.
* Added `openpyxl` as a package dependency.

### DGR Calculations

* Retained all `DGR` calculations introduced in version `0.1.0`.
* Retained plant and inverter-level solar performance calculations.
* Added inverter generation sum calculation.
* Added inverter Specific Yield comparison functionality.

### Documentation

* Updated README with Excel DGR preparation functionality.
* Updated package usage examples.
* Updated project structure documentation.
* Updated roadmap and package description.
* Added documentation for `Prepare_DGR`.

### Package

* Version updated from `0.1.0` to `0.2.0`.
* Python 3.10+ supported.
* Added `openpyxl>=3.1` as a runtime dependency.
* Package import now supports:

```python
from Solar_Plant_DGR import DGR, Prepare_DGR
```

## [0.1.0] - 2026-08-20

### Added

* Initial release of Solar Plant DGR.
* Added `DGR` class.
* Added plant input validation.
* Added support for integer and floating-point numerical inputs.
* Added default values for DGR constructor parameters.
* Added Performance Ratio (PR) calculation.
* Added AC Capacity Utilization Factor (AC CUF) calculation.
* Added DC Capacity Utilization Factor (DC CUF) calculation.
* Added Plant Specific Yield calculation.
* Added Inverter Specific Yield calculation.
* Added Inverter Performance Ratio calculation.
* Added Expected Generation calculation.
* Added generation calculation from meter readings.
* Added plant internal generation difference calculation.
* Added cumulative radiation calculation.
* Added generation deviation calculation.
* Added grid availability calculation.
* Added plant availability calculation.
* Added DC/AC ratio calculation.

### Documentation

* Added README.md.
* Added CONTRIBUTING.md.
* Added CHANGELOG.md.
* Added MIT License.
* Added package configuration using `pyproject.toml`.

### Package

* Initial package version: `0.1.0`.
* Python 3.10+ supported.
* Package import available through:

```python
from Solar_Plant_DGR import DGR
```

[0.2.0]: https://github.com/harshitchouhan2/Solar-Plant-DGR/releases/tag/v0.2.0
[0.1.0]: https://github.com/harshitchouhan2/Solar-Plant-DGR/releases/tag/v0.1.0