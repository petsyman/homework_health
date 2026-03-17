import pandas as pd
import os
from pathlib import Path


def clean_death_data():
    """
    Clean the death dataset: handle missing values, standardize formats,
    rename columns, and validate data types.
    """
    # Read the deaths CSV file
    deaths_file = Path(__file__).parent.parent.parent / "Number of Deaths for Different Sexes and Crude Death Rate, 1981-2023 (EN).csv"

    df_deaths = pd.read_csv(deaths_file, encoding='utf-8-sig')

    # Rename columns to standardized names
    df_deaths.columns = ['year', 'crude_death_rate', 'male_deaths', 'female_deaths']

    # Remove rows with empty or invalid data
    df_deaths = df_deaths[df_deaths['year'].notna()]
    df_deaths = df_deaths[df_deaths['year'] != '']

    # Convert year to integer
    df_deaths['year'] = pd.to_numeric(df_deaths['year'], errors='coerce')

    # Remove rows where year conversion failed
    df_deaths = df_deaths[df_deaths['year'].notna()]

    # Remove duplicate years (keeping first occurrence)
    df_deaths = df_deaths.drop_duplicates(subset=['year'], keep='first')

    # Clean numeric columns - remove commas and convert
    df_deaths['male_deaths'] = df_deaths['male_deaths'].astype(str).str.replace(',', '').replace('testing', pd.NA)
    df_deaths['female_deaths'] = df_deaths['female_deaths'].astype(str).str.replace(',', '').replace('testing', pd.NA)

    df_deaths['crude_death_rate'] = pd.to_numeric(df_deaths['crude_death_rate'], errors='coerce')
    df_deaths['male_deaths'] = pd.to_numeric(df_deaths['male_deaths'], errors='coerce')
    df_deaths['female_deaths'] = pd.to_numeric(df_deaths['female_deaths'], errors='coerce')

    # Convert year to integer
    df_deaths['year'] = df_deaths['year'].astype(int)

    return df_deaths


def clean_birth_data():
    """
    Clean the birth dataset: handle missing values, standardize formats,
    rename columns, and validate data types.
    """
    # Read the births CSV file
    births_file = Path(__file__).parent.parent.parent / "Number of Known Births for Different Sexes and Crude Birth Rate 1981-2024(en).csv"

    df_births = pd.read_csv(births_file, encoding='utf-8-sig')

    # Rename columns to standardized names
    df_births.columns = ['year', 'crude_birth_rate', 'male_births', 'female_births']

    # Remove rows with empty or invalid data
    df_births = df_births[df_births['year'].notna()]
    df_births = df_births[df_births['year'] != '']

    # Convert year to integer
    df_births['year'] = pd.to_numeric(df_births['year'], errors='coerce')

    # Remove rows where year conversion failed
    df_births = df_births[df_births['year'].notna()]

    # Convert all numeric columns
    df_births['crude_birth_rate'] = pd.to_numeric(df_births['crude_birth_rate'], errors='coerce')
    df_births['male_births'] = pd.to_numeric(df_births['male_births'], errors='coerce')
    df_births['female_births'] = pd.to_numeric(df_births['female_births'], errors='coerce')

    # Convert year to integer
    df_births['year'] = df_births['year'].astype(int)

    return df_births


def merge_datasets(df_deaths, df_births):
    """
    Merge the two datasets on the 'year' field using full outer join.
    """
    merged_df = pd.merge(df_deaths, df_births, on='year', how='outer')

    # Sort by year
    merged_df = merged_df.sort_values('year').reset_index(drop=True)

    return merged_df


def save_merged_data(merged_df, output_path=None):
    """
    Save the merged dataset to a CSV file.
    """
    if output_path is None:
        output_path = Path(__file__).parent.parent.parent / "data_merged.csv"

    merged_df.to_csv(output_path, index=False, encoding='utf-8-sig')

    return output_path


def get_cleaned_merged_data():
    """
    Main function to clean and merge the datasets.
    Returns the cleaned and merged DataFrame.
    """
    df_deaths = clean_death_data()
    df_births = clean_birth_data()
    merged_df = merge_datasets(df_deaths, df_births)

    return merged_df

