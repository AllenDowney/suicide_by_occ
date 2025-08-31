# Suicide by Occupation Analysis

This repository contains analysis of suicide rates by occupation and education using multiple data sources from the CDC, Bureau of Labor Statistics, and US Census.

## Project Overview

This research project analyzes suicide mortality patterns by:
- **Occupation** (using 2023 CDC Multiple Cause of Death data)
- **Education level** (comparing 2000 and 2023 data)
- **Gender** (stratified analysis)

The analysis follows methodologies similar to CDC research papers, calculating age-adjusted suicide rates per 100,000 population for different demographic and occupational groups.

## Data Sources

### Primary Data
- **CDC Multiple Cause of Death (MCOD) Public-Use Microdata**
  - [2023 MCOD data](https://www.cdc.gov/nchs/data_access/vitalstatsonline.htm) - Used for occupational suicide analysis
  - [2000 MCOD data](https://www.cdc.gov/nchs/data_access/vitalstatsonline.htm) - Used for education trend analysis
  - Documentation: [MCOD Field Specifications](https://www.cdc.gov/nchs/nvss/mortality_public_use_data.htm)

### Employment/Population Data
- **Bureau of Labor Statistics (BLS) Employment Counts**
  - [Current Population Survey Employment Data](https://www.bls.gov/cps/cps_aa2023.htm#charemp)
  - Used for denominator population counts by occupation and gender

- **US Census American Community Survey (ACS)**
  - [Male Employment Table](https://data.census.gov/table/ACSDT1Y2023.B24115)
  - [Female Employment Table](https://data.census.gov/table/ACSDT1Y2023.B24116)
  - 1-year estimates for 2023

- **Occupation Code Reference**
  - [2018 Census Occupation Codes](https://www.cdc.gov/niosh/surveillance/noms/tips-for-analyzing.html)

## Repository Structure

```
suicide_by_occ/
├── data/                    # Data files
│   ├── bls/               # BLS employment data
│   ├── census/            # Census ACS data
│   ├── final/             # Processed output files
│   └── mcod/              # CDC mortality data (raw and parsed)
├── nb/                     # Jupyter notebooks
│   ├── 01_explore_2023MCOD.ipynb      # Initial data exploration
│   ├── 02_calculating_rates.ipynb     # Suicide rate calculations
│   └── 03_extra_analysis.ipynb        # Education trend analysis
├── scripts/                # Data processing scripts
│   ├── 00_getData_setEnv.sh           # Setup and data download
│   ├── 01_parse_raw_MCOD2023.py      # Parse 2023 MCOD data
│   └── 02_parse_raw_MCOD2000.py      # Parse 2000 MCOD data
├── requirements.txt         # Python dependencies
└── README.md              # This file
```

## Setup Instructions

### Prerequisites
- Python 3.x
- curl (for downloading data)
- unzip (for extracting archives)
- bash shell

### Initial Setup

1. **Clone the repository and navigate to the root directory:**
   ```bash
   cd suicide_by_occ
   ```

2. **Run the setup script from the root directory:**
   ```bash
   source scripts/00_getData_setEnv.sh
   # OR
   . scripts/00_getData_setEnv.sh
   ```

   **Important:** Run this from the root directory, not from the `scripts/` directory.

### What the Setup Script Does

The `00_getData_setEnv.sh` script will:
1. Download CDC MCOD data files (2000 and 2023)
2. Extract the fixed-width data files
3. Set up a Python virtual environment
4. Install required packages (`pandas`, `jupyter`, `openpyxl`)
5. Run Python scripts to parse the fixed-width MCOD files
6. Compress the parsed CSV files

## Workflow

### 1. Data Exploration (`01_explore_2023MCOD.ipynb`)
- Load and examine the 2023 MCOD parsed data
- Explore demographic breakdowns (gender, age, education)
- Analyze suicide patterns and occupation coding

### 2. Rate Calculations (`02_calculating_rates.ipynb`)
- Calculate suicide rates by occupation and gender
- Use BLS employment data for population denominators
- Generate rate tables for 2-digit and 4-digit occupation codes

### 3. Education Analysis (`03_extra_analysis.ipynb`)
- Compare suicide rates by education level (2000 vs 2023)
- Analyze trends in suicide rates by gender and education
- Use Census ACS data for population estimates

## Output Files

The analysis produces several key output files in `data/final/`:
- `rates_2digit.csv` - Suicide rates by 2-digit occupation codes
- `rates_4digit.csv` - Suicide rates by 4-digit occupation codes
- `rates_4digit_men.csv` - Male-specific rates by 4-digit codes
- `rates_4digit_women.csv` - Female-specific rates by 4-digit codes
- `suicide_by_educ.csv` - Suicide rates by education level

## Key Limitations

1. **Occupation Coding**: Some suicide deaths have unlisted occupations, which may bias estimates
2. **Population Mismatch**: Numerator (usual occupation) vs denominator (current employment) may not align perfectly
3. **Data Quality**: Relies on death certificate accuracy and completeness

## Dependencies

- `pandas` - Data manipulation and analysis
- `jupyter` - Interactive notebook environment
- `openpyxl` - Excel file handling for Census data

## Notes

- The MCOD data files are large (~1GB each) and may take time to download
- The parsing scripts handle fixed-width format conversion to CSV
- All analysis uses public-use data to maintain privacy standards
- The methodology follows CDC research practices for mortality analysis

## Troubleshooting

- **Permission errors**: Ensure the setup script is executable (`chmod +x scripts/00_getData_setEnv.sh`)
- **Download failures**: Check internet connection and CDC server availability
- **Memory issues**: The MCOD files are large; ensure sufficient disk space (~3GB)
- **Python errors**: Verify Python 3.x is installed and accessible

## Citation

If using this analysis in research, please cite the original data sources:
- CDC Multiple Cause of Death data
- Bureau of Labor Statistics employment data
- US Census American Community Survey data
