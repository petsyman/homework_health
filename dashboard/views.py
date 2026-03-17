from django.shortcuts import render
from django.http import HttpResponse
import csv
from data_management.models import BirthDeathData


def dashboard(request):
    """Display the Birth and Death data dashboard"""
    data = BirthDeathData.objects.all().order_by('year')
    context = {
        'data': data,
        'total_records': data.count(),
    }
    return render(request, 'dashboard/dashboard.html', context)


def export_csv(request):
    """Export the merged dataset as CSV"""
    # Create the HttpResponse object with CSV header
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="birth_death_data.csv"'

    writer = csv.writer(response)

    # Write header
    writer.writerow([
        'Year',
        'Crude Death Rate',
        'Male Deaths',
        'Female Deaths',
        'Crude Birth Rate',
        'Male Births',
        'Female Births'
    ])

    # Write data rows
    data = BirthDeathData.objects.all().order_by('year')
    for record in data:
        writer.writerow([
            record.year,
            record.crude_death_rate if record.crude_death_rate else '',
            record.male_deaths if record.male_deaths else '',
            record.female_deaths if record.female_deaths else '',
            record.crude_birth_rate if record.crude_birth_rate else '',
            record.male_births if record.male_births else '',
            record.female_births if record.female_births else '',
        ])

    return response
