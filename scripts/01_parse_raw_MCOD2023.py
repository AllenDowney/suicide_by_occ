from typing import Dict, Generator
import csv
import os

"""
This script reads lines from a fixed-width CDC MCOD 2023 file, and selects only certain fields ;
The MCOD public-use microdata page is located here: https://www.cdc.gov/nchs/data_access/vitalstatsonline.htm ;
The documentation (field-character positions, etc.) is located here: https://www.cdc.gov/nchs/nvss/mortality_public_use_data.htm

The function, 'read_a_line_MCOD', selects the following fields:
- Resident Status (position 20)
- Education (position 63)
- Month of Death (position 65-66)
- Sex (position 69)
- Age [Recode 52] (position 75-76)
- Age [Recode 27] (position 77-78)
- Age [Recode 12] (position 79-80)
- Marital Status (position 84)
- Work Injury (position 106)
- Manner of Death (position 107)
- Race [Recode 6] (position 450)
- Hispanic Status (position 484-486) 
- Occupation [4-digit] (position 806-809)
- Occupation [Recode 2] (position 810-811)
- Industry [4-digit] (position 812-815)
- Industry [Recode 2] (position 816-817)

NB:
The starting positions above will be decreased by 1 (given Python's zero-based-indexing),
and position ranges will have end-point extended by 1 (given Python's exclusive end-point-slicing),
though the ending index number will stay the same as above (given Python's zero-based-indexing, again) ;
"""

def read_a_line_MCOD(f_name: str) -> Generator[Dict[str,str]]:  # not sure if this type-annotation is correct
    """read lines from a CDC MCOD fixed-width file; select certain fields"""
    with open(f_name, 'r') as file:
        for line in file:
            yield {
                'resident_status': line[19],
                'educ': line[62],
                'month_death': line[64:66].strip(),
                'sex': line[68],
                'age_r52': line[74:76].strip(),
                'age_r27': line[76:78].strip(),
                'age_r12': line[78:80].strip(),
                'mar_stat': line[83],
                'work_injury': line[105],
                'man_death': line[106],
                'race_r6': line[449],
                'hispan': line[483:486].strip(),
                'occ_4': line[805:809].strip(),
                'occ_2': line[809:811].strip(),
                'ind_4': line[811:815].strip(),
                'ind_2': line[815:817].strip()
            }


def main():
    """read a line -> convert to dict -> write to csv file"""
    with open(os.path.join('data','mcod','mcod_2023_parsed.csv'), 'w') as csv_f:
        fields = [
            'resident_status', 
            'educ', 
            'month_death', 
            'sex', 'age_r52', 'age_r27', 'age_r12',
            'mar_stat', 
            'work_injury', 
            'man_death', 
            'race_r6', 'hispan', 
            'occ_4', 'occ_2', 
            'ind_4', 'ind_2'
        ]
        writer = csv.DictWriter(csv_f, fields)
        writer.writeheader()

        for obs in read_a_line_MCOD(os.path.join('data','mcod','mcod_2023_raw_dat')):
            writer.writerow(obs)


if __name__ == '__main__':
    main()