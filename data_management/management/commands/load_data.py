from django.core.management.base import BaseCommand
import pandas as pd
from data_management.models import BirthDeathData
from data_management.scripts.clean_data import get_cleaned_merged_data


class Command(BaseCommand):
    help = 'Load birth and death data from cleaned CSV files into the database'

    def handle(self, *args, **options):
        # Clean and merge the datasets
        self.stdout.write(self.style.SUCCESS('Starting data cleaning and merging...'))
        merged_df = get_cleaned_merged_data()
        self.stdout.write(self.style.SUCCESS(f'Successfully cleaned and merged data. Total records: {len(merged_df)}'))

        # Clear existing data
        self.stdout.write('Clearing existing records...')
        BirthDeathData.objects.all().delete()

        # Insert data into database
        self.stdout.write('Inserting data into database...')
        records_created = 0
        records_errors = 0

        for _, row in merged_df.iterrows():
            try:
                BirthDeathData.objects.create(
                    year=int(row['year']),
                    crude_death_rate=row['crude_death_rate'] if pd.notna(row['crude_death_rate']) else None,
                    male_deaths=row['male_deaths'] if pd.notna(row['male_deaths']) else None,
                    female_deaths=row['female_deaths'] if pd.notna(row['female_deaths']) else None,
                    crude_birth_rate=row['crude_birth_rate'] if pd.notna(row['crude_birth_rate']) else None,
                    male_births=row['male_births'] if pd.notna(row['male_births']) else None,
                    female_births=row['female_births'] if pd.notna(row['female_births']) else None,
                )
                records_created += 1
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Error inserting year {row["year"]}: {str(e)}'))
                records_errors += 1

        self.stdout.write(
            self.style.SUCCESS(f'Successfully loaded {records_created} records. Errors: {records_errors}')
        )


