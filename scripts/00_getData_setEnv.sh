#!/bin/bash

# feel free to change the above path
# RUN THIS FILE FROM THE ROOT DIRECTORY, NOT FROM THE scripts DIR
# e.g. run like this:   . scripts/00_get_MCOD_raw_data.sh

# download the CDC MCOD DATA
# 2000 and 2023
# page with links here: https://www.cdc.gov/nchs/data_access/vitalstatsonline.htm
echo "--------------------DOWNLOADING CDC MCOD DATA--------------------"
MCOD2023_URL="https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/DVS/mortality/mort2023us.zip"
MCOD2000_URL="https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/DVS/mortality/mort2000us.zip"

# YOU WILL NEED CURL FOR THIS
# download
curl -o data/mcod/mcod_2023_raw.zip $MCOD2023_URL    # 2023
curl -o data/mcod/mcod_2000_raw.zip $MCOD2000_URL    # 2000

# YOU WILL NEED UNZIP FOR THIS
unzip data/mcod/mcod_2023_raw.zip -d data/mcod/
unzip data/mcod/mcod_2000_raw.zip -d data/mcod/

# rename files
mv data/mcod/VS23MORT.DUSMCPUB_r20241030 data/mcod/mcod_2023_raw_dat
mv data/mcod/Mort00us.dat data/mcod/mcod_2000_raw_dat

# SET UP ENV
echo "--------------------SETTING UP PYTHON ENV--------------------"
python3 -m venv venv
. venv/bin/activate 
pip install -r requirements.txt

# get compressed and cleaned files
echo "--------------------CLEANING MCOD FILES--------------------"
python3 scripts/01_parse_raw_MCOD2023.py
python3 scripts/02_parse_raw_MCOD2000.py
gzip -k data/mcod/mcod_2000_parsed.csv data/mcod/mcod_2023_parsed.csv

# DEACTIVATE VENV
deactivate