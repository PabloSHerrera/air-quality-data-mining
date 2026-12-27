# Air Quality Data Mining

Daily air quality readings from 16 cities around the world, cleaned and combined into a single dataset of 56,891 records (2014 to 2024) with Python and pandas.

## What it does

1. **Loads** one file per city. The original files do not all have the same columns.
2. **Combines** them, keeping the variables that every city shares: PM2.5, O3 and NO2.
3. **Calculates** an air quality value for each day, as the highest of the three readings.
4. **Classifies** each day by its PM2.5 level, from *Good* to *Hazardous*.

## Cities

Ahmedabad, Beijing, Guadalajara, Houston, Karamay, Las Condes, Lisbon, London, Madrid, New York, Paris, São Paulo, Tokyo, Toronto, Xingin and Zhuzhou.

The `data` folder also has a file for Ukkel, which is not part of the final dataset.

## Notes on the data

Missing readings are stored as 0, so days without a PM2.5 reading appear as *Good*. Keep this in mind before drawing conclusions from the categories.

## Files

| File | Description |
|---|---|
| `air_quality.ipynb` | Notebook with the full process |
| `air_quality.py` | The same process as a Python script |
| `data/` | One CSV file per city |

## How to run

```bash
git clone https://github.com/PabloSHerrera/air-quality-data-mining.git
cd air-quality-data-mining
pip install -r requirements.txt
python air_quality.py
```

## Author

Developed by Pablo Herrera in 2024 for the Data Mining course at Universidad del Valle de Guatemala.
