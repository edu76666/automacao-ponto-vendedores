# Automação de Ponto - Vendedores Externos

Script that automatically generates work schedules for external sellers.

## Description
Reads a list of sellers from a CSV file and generates a complete punch schedule,
calculating business days for the period from the 21st to the 20th of the next month.

## Technologies
- Python
- pandas
- datetime
- csv

## How it works
1. Reads sellers from `vendedores.csv`
2. Automatically calculates the current period (21st to 20th)
3. Filters business days (excludes weekends)
4. Generates `pontos_gerados.csv` with 4 daily punch times

## Punch times
- Entry: 08:00
- Lunch out: 12:00
- Lunch return: 13:12
- Exit: 18:00