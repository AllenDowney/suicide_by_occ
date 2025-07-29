from typing import Dict, Generator
import csv
import os

"""
This script reads lines from a fixed-width CDC MCOD 2000 file, and selects only certain fields ;
The MCOD public-use microdata page is located here: https://www.cdc.gov/nchs/data_access/vitalstatsonline.htm ;
The documentation (field-character positions, etc.) is located here: https://www.cdc.gov/nchs/nvss/mortality_public_use_data.htm

The function, 'read_a_line_MCOD', selects the following fields:
- Education 52-53 (position 52-53)
- Sex (position 59)
- Age [Recode 12] (position 71-72)
- Manner of Death (position 139)

NB:
The starting positions above will be decreased by 1 (given Python's zero-based-indexing),
and position ranges will have end-point extended by 1 (given Python's exclusive end-point-slicing),
though the ending index number will stay the same as above (given Python's zero-based-indexing, again) ;

NB:
For the 2000 data, we only need educ x sex x age, so this will be a lot simpler. I could've just had this in the
other script, but I split them up for sake of clarity.
"""

def read_a_line_MCOD(f_name: str) -> Generator[Dict[str,str]]:  # not sure if this type-annotation is correct
    """read lines from a CDC MCOD fixed-width file; select certain fields"""
    with open(f_name, 'r') as file:
        for line in file:
            yield {
                'educ': line[51:53],
                'sex': line[58],
                'age_r12': line[70:72].strip(),
                'man_death': line[138]
            }


def main():
    """read a line -> convert to dict -> write to csv file"""
    with open(os.path.join('data','mcod','mcod_2000_parsed.csv'), 'w') as csv_f:
        fields = [
            'educ', 
            'sex', 
            'age_r12',
            'man_death'
        ]
        writer = csv.DictWriter(csv_f, fields)
        writer.writeheader()

        for obs in read_a_line_MCOD(os.path.join('data','mcod','mcod_2000_raw_dat')):
            writer.writerow(obs)


if __name__ == '__main__':
    main()