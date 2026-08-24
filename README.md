# Solar Plant DGR

A lightweight Python library for calculating key performance indicators used in Solar Plant Daily Generation Reports (DGR) and preparing DGR Excel workbooks.

Solar Plant DGR provides reusable functions for plant-level and inverter-level solar performance calculations such as Performance Ratio (PR), AC CUF, DC CUF, Specific Yield, inverter performance, expected generation, availability, generation deviation, and DC/AC ratio.

The package also provides `Prepare_DGR` for creating, formatting, updating, and saving Excel-based DGR workbooks using SCADA and plant data.

## Installation

Install the package from PyPI:

```bash
pip install solar-plant-dgr
```

## Quick Start

### Solar Plant Calculations

```python
from Solar_Plant_DGR import DGR

dgr = DGR(
    plant_ac_capacity=80.0,
    plant_dc_capacity=108.0,
    generation=323.02,
    poa_radiation=3.95
)

print("PR:", dgr.calculate_pr())
print("AC CUF:", dgr.calculate_ac_cuf())
print("DC CUF:", dgr.calculate_dc_cuf())
print("Specific Yield:", dgr.calculate_sp_yield())
```

### Excel DGR Preparation

```python
from Solar_Plant_DGR import Prepare_DGR

dgr = Prepare_DGR(
    sheet_name=[
        "Summary",
        "Main Meter Reading",
        "Inv_Energy",
        "Inverter Peak Power",
        "WMS"
    ],
    header_name={
        "Summary": [
            "Date",
            "Inv_Total_Generation",
            "Plant_Total_generation",
            "Performance_ratio"
        ]
    }
)

wb = dgr.create_first_time_workbook()
dgr.freeze_all_sheet_row(wb)
dgr.save_dgr(wb)
```

## Features

### Solar Plant Analytics

* Performance Ratio (PR)
* AC Capacity Utilization Factor (AC CUF)
* DC Capacity Utilization Factor (DC CUF)
* Plant Specific Yield
* Inverter-wise Specific Yield
* Inverter-wise Performance Ratio
* Expected Generation
* Generation from meter readings
* Plant internal generation difference
* Inverter generation sum
* Inverter Specific Yield comparison
* Cumulative radiation
* Generation deviation
* Grid availability
* Plant availability
* DC/AC ratio
* Basic input validation
* Integer and floating-point input support

### Excel DGR Preparation

* Create new Excel workbooks
* Create worksheets
* Delete worksheets
* Rename worksheets
* Change active worksheet
* Check worksheet existence
* Check header existence
* Read worksheet headers
* Read worksheet row data
* Freeze rows
* Write values to specific cells
* Append rows
* Insert daily DGR data
* Create formatted headers
* Create complete first-time DGR workbooks
* Load existing workbooks
* Save DGR workbooks

## Main Classes

The package currently provides two main classes:

```python
from Solar_Plant_DGR import DGR, Prepare_DGR
```

### `DGR`

The `DGR` class contains the solar plant performance calculations.

### Constructor

```python
DGR(
    plant_ac_capacity=0.0,
    plant_dc_capacity=0.0,
    generation=0.0,
    poa_radiation=0.0,
    inv_generation=None,
    inv_dc_cap=None
)
```

### Parameters

| Parameter           | Type           | Description                 |
| ------------------- | -------------- | --------------------------- |
| `plant_ac_capacity` | `int \| float` | Installed AC plant capacity |
| `plant_dc_capacity` | `int \| float` | Installed DC plant capacity |
| `generation`        | `int \| float` | Plant generation            |
| `poa_radiation`     | `int \| float` | Plane of Array radiation    |
| `inv_generation`    | `dict`         | Inverter-wise generation    |
| `inv_dc_cap`        | `dict`         | Inverter-wise DC capacity   |

## DGR Calculations

### Performance Ratio

```python
dg.calculate_pr()
```

Formula:

```text
PR = Generation × 100 / (POA Radiation × DC Capacity)
```

### AC CUF

```python
dg.calculate_ac_cuf()
```

Formula:

```text
AC CUF = Generation × 100 / (24 × AC Capacity)
```

### DC CUF

```python
dg.calculate_dc_cuf()
```

Formula:

```text
DC CUF = Generation × 100 / (24 × DC Capacity)
```

### Specific Yield

```python
dg.calculate_sp_yield()
```

Formula:

```text
Specific Yield = Generation / DC Capacity
```

### Inverter Specific Yield

```python
dg.calculate_inv_sp_yield()
```

Returns inverter-wise Specific Yield.

### Inverter Performance Ratio

```python
dg.calculate_inv_pr()
```

Returns inverter-wise Performance Ratio.

### Expected Generation

```python
dg.calculate_expected_generation(averaage_PR=78)
```

Formula:

```text
Expected Generation =
DC Capacity × Target PR × POA Radiation / 100
```

### Generation From Meter Readings

```python
dg.find_generation_by_reading(
    last_reading=100,
    current_reading=200
)
```

Formula:

```text
Generation = Current Reading - Last Reading
```

### Plant Internal Generation Difference

```python
dg.calculate_plant_generation_loss()
```

Compares inverter generation against plant generation.

### Cumulative Radiation

```python
dg.calculate_cumulative_radiation(
    [1000, 4000, 2000, 8000, 10000]
)
```

### Generation Deviation

```python
dg.generation_daviation(average_PR=90)
```

Formula:

```text
Generation Deviation =
Expected Generation - Actual Generation
```

### Grid Availability

```python
dg.calculate_grid_availability(
    total_generation_minutes=720,
    grid_breakdown_minutes=18
)
```

Formula:

```text
Grid Availability =
(1 - Grid Breakdown Minutes / Total Generation Minutes) × 100
```

### Plant Availability

```python
dg.calculate_plant_availability(
    total_generation_minutes=720,
    plant_breakdown_minutes=198
)
```

Formula:

```text
Plant Availability =
(1 - Plant Breakdown Minutes / Total Generation Minutes) × 100
```

### DC/AC Ratio

```python
dg.dc_ac_ratio(
    dc_capacity=108,
    ac_capacity=80
)
```

Formula:

```text
DC/AC Ratio = DC Capacity / AC Capacity
```

### Inverter Generation Sum

```python
dg.inv_generation_sum()
```

Returns the total generation from the configured inverter generation dictionary.

### Inverter Specific Yield Comparison

```python
dg.inv_sp_yield_compare()
```

Returns the percentage difference of each inverter's Specific Yield relative to the highest inverter Specific Yield.

## `Prepare_DGR`

The `Prepare_DGR` class provides Excel workbook preparation functionality.

```python
from Solar_Plant_DGR import Prepare_DGR
```

### Create a Workbook

```python
dgr = Prepare_DGR(
    sheet_name=["Summary", "Inv_Energy", "WMS"],
    header_name={
        "Summary": [
            "Date",
            "Plant_Total_generation",
            "Performance_ratio"
        ],
        "Inv_Energy": [
            "Date",
            "Block-1 Inv-01",
            "Block-1 Inv-02"
        ]
    }
)

wb = dgr.create_first_time_workbook()
```

### Freeze All Worksheet Headers

```python
dgr.freeze_all_sheet_row(wb)
```

### Add Daily DGR Data

```python
data = {
    "Summary": {
        "Date": "2026-08-25",
        "Plant_Total_generation": 323.02,
        "Performance_ratio": 82.4
    }
}

dgr.update_dgr_for_today(wb, data)
```

### Save the DGR

```python
dgr.save_dgr(wb)
```

If a filename is not supplied, the library automatically creates one using India Standard Time.

## Units Used

The primary units used by the library are:

| Parameter             | Unit    |
| --------------------- | ------- |
| DC Installed Capacity | kWp     |
| DC Power              | kW      |
| POA/GTI/GHI           | kWh/m²  |
| DC Voltage            | V       |
| DC Current            | A       |
| Frequency             | Hz      |
| Cabinet Temperature   | °C      |
| Specific Yield        | kWh/kWp |
| Energy Till Date      | MWh     |
| Voltage               | V       |
| Current               | A       |
| Today's Energy        | kWh     |
| Active Power          | kW      |
| AC Power Percent      | %       |
| Reactive Power        | kVAR    |
| Temperature           | °C      |
| Specific Power        | kW/kWp  |
| PR                    | %       |
| DC CUF                | %       |
| AC CUF                | %       |

## Input Validation

The `DGR` class provides:

```python
dg.validate()
```

The validation function checks:

* AC capacity
* DC capacity
* Plant generation
* POA radiation
* Inverter generation dictionary
* Inverter DC capacity dictionary

AC capacity, DC capacity, and POA radiation must be greater than zero for calculations that require them.

## Dependencies

The package uses:

* Python 3.10+
* `openpyxl >= 3.1`

## Project Structure

```text
Solar-Plant-DGR/
│
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── Solar_Plant_DGR/
│   ├── __init__.py
│   ├── dgr.py
│   └── create_dgr_file.py
├── pyproject.toml
├── requirements.txt
└── test.py
```

## Development

Clone the repository:

```bash
git clone https://github.com/harshitchouhan2/Solar-Plant-DGR.git
cd Solar-Plant-DGR
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install the package in editable mode:

```bash
pip install -e .
```

Run the test file:

```bash
python test.py
```

Build the package:

```bash
python -m build
```

Validate the package:

```bash
python -m twine check dist/*
```

## Version

Current version:

```text
0.2.0
```

This is the second Alpha release.

## Roadmap

Future versions may include:

* Inverter availability
* Inverter loss analysis
* Grid loss calculation
* Curtailment loss calculation
* Advanced generation loss analysis
* Weather-based analysis
* Temperature derating
* Reactive power calculations
* Power factor analysis
* SCADA data analysis
* Automated DGR reporting
* More advanced Excel formatting and report automation
* Automated testing and CI/CD

## License

This project is licensed under the MIT License.

See [LICENSE](LICENSE) for details.

## Author

**Harshit Chouhan**

Solar Energy Engineer | Python Developer

GitHub: https://github.com/harshitchouhan2

## Disclaimer

This library is intended to provide calculation utilities for solar plant analysis and reporting.

Users should verify calculations against their plant's engineering standards, contractual definitions, equipment specifications, and applicable reporting requirements before using the results for official or commercial reporting.