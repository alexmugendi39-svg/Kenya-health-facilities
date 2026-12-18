# Kenya Health Facilities Per County

An analysis of public health facility data across all 47 counties in Kenya.

## Question
Which counties have the most health facilities, and which have the fewest?
What types of facilities are they, and who owns them?

## Data Source
Kenya Master Health Facility List (KMHFL), 【entity-Ministry of Health¦canonical_name=Ministry of Health】,
via Humanitarian Data Exchange (HDX).
File: `kenya-health-facilities-2017_08_02.xlsx`
- 8,932 facilities
- 22 columns
- 47 counties, 0 missing county values

## Key Findings

### 1. Facilities by County
- **Nairobi has the most facilities: 783**
- Followed by Meru (429), Kiambu (416), Nakuru (357)
- **Lamu has the fewest: 47**, followed by Isiolo (49) and Tana River (55)
- Nairobi has about 16x more facilities than Lamu

![Top 10 Counties](output/top10_counties.png)

### 2. Facility Type
- Dispensaries and clinics: 6,605 (about 74% of all facilities)
- Basic primary health care facilities: 1,500
- Primary care hospitals: 386
- Secondary care hospitals: 159

Most facilities are small outpatient clinics, hospitals are few.

### 3. Ownership
- 【entity-Ministry of Health¦canonical_name=Ministry of Health】: 4,370 (about half)
- Private practice / private enterprise: over 2,900 combined
- Faith-based organizations: about 900 combined

Government provides about half, private and faith-based provide the rest.

### 4. KEPH Level
- Level 2: 7,127
- Level 3: 1,317
- Level 4: 454
- Level 5: 18
- Level 6: 4

## Cleaning Done
- County names standardized from `NAIROBI` to `Nairobi` (Title Case)
- Fixed spelling: `ELEGEYO-MARAKWET` -> `Elgeyo-Marakwet`
- Checked missing values: 0 missing in County
- Created summary table: `data/clean/facilities_per_county.csv`

## How to Run
```bash
pip install pandas openpyxl matplotlib
python analysis.py