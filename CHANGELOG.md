
# Changelog

All notable changes to PhoenixProject will be
documented in this file.

The format is based on Keep a Changelog,
and this project follows Semantic Versioning.

## [1.0.1] - 2026-12-23

### Added

- DataTypeConverter module.
- Configurable numeric column conversion.
- Configurable date column conversion.
- Mixed date format support.
- Detection of invalid numeric and date values.
- Handling of non-finite numeric values.
- Detailed conversion reports.
- Invalid value traceability.
- Pre-conversion data preservation.
- Pre-conversion validation.
- Type conversion metrics in the audit workspace.
- Detailed invalid value tables in the interface.
- Type Conversions worksheet in Excel reports.
- Invalid Values worksheet in Excel reports.
- Automated tests for data type conversion.

### Changed

- Updated the data processing pipeline to include
  type conversion.
- Extended validation to three processing stages.
- Updated final data profiling to use converted data.
- Updated auditing to include converted datasets.
- Extended Excel reports from eight to ten worksheets.
- Updated executive summary indicators.
- Updated application version to 1.0.1.
- Expanded the automated test suite to 32 tests.

### Fixed

- Fixed numeric statistics not being generated for
  explicitly converted mixed-type columns.
- Fixed the pipeline discarding converted datasets.
- Removed duplicate validation table definitions
  in the report generator.
- Improved traceability of invalid values after
  type conversion.

### Validation

- 32 automated tests passed.
- Numeric and date conversions manually verified.
- Conversion audit interface manually verified.
- Excel conversion reports manually verified.

## [1.0.0]

### Added

- Initial public release of PhoenixProject.
- Excel and CSV data importing.
- Configurable spreadsheet import settings.
- Automated data cleaning.
- Data quality validation.
- Descriptive data profiling.
- Numeric and categorical analysis.
- Data processing pipeline.
- Data auditing and retention analysis.
- Interactive Streamlit application.
- Seven dedicated application workspaces.
- Processed Excel spreadsheet export.
- Comprehensive eight-worksheet Excel reports.
- Excel formula injection mitigation.
- Automated testing infrastructure.
- Custom monochromatic dark interface.
- Project documentation and application screenshots.

[1.0.1]: https://github.com/vlgkkkjsj/PhoenixProject/releases/tag/v1.0.1
[1.0.0]: https://github.com/vlgkkkjsj/PhoenixProject/releases/tag/v1.0.0
