# Birth & Death Database Django Project

A Django-based application for managing and displaying birth and death statistics data from 1981-2024. The project merges two CSV datasets and provides a professional dashboard with export functionality.

## Project Overview

- **Purpose**: Consolidate and visualize birth and death statistics data
- **Data Coverage**: 1981-2024 (merged from two datasets)
- **Features**: 
  - Data cleaning and merging
  - Django Admin interface for data verification
  - Professional responsive dashboard
  - CSV export functionality

## Project Structure

```
health_dept/
├── health_project/          # Main Django project configuration
│   ├── settings.py         # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py
├── data_management/         # Data import and admin interface
│   ├── models.py          # BirthDeathData model
│   ├── admin.py           # Django Admin configuration
│   ├── management/
│   │   └── commands/
│   │       └── load_data.py    # Management command to load data
│   └── scripts/
│       └── clean_data.py       # Data cleaning and merging logic
├── dashboard/               # Frontend dashboard
│   ├── views.py           # Dashboard and export views
│   ├── urls.py            # Dashboard URL patterns
│   └── templates/
│       └── dashboard/
│           └── dashboard.html  # Main dashboard template
├── manage.py              # Django management script
├── db.sqlite3            # SQLite database
└── requirements.txt      # Python dependencies
```

## Setup Instructions

### Prerequisites
- Python 3.13+
- pip package manager

### Installation Steps

1. **Clone/Navigate to project directory**
   ```bash
   cd D:\hon\health_dept
   ```

2. **Create and activate virtual environment** (if not already done)
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Load data from CSV files**
   ```bash
   python manage.py load_data
   ```

6. **Create admin user** (if not already done)
   ```bash
   python manage.py createsuperuser
   ```

7. **Start development server**
   ```bash
   python manage.py runserver
   ```

   The application will be available at:
   - **Dashboard**: http://localhost:8000/
   - **Admin Interface**: http://localhost:8000/admin/

### Default Admin Credentials
- **Username**: admin
- **Password**: admin123

## Using the Application

### Dashboard (http://localhost:8000/)
- View all birth and death statistics in a responsive table
- See key metrics in stat cards
- Export data to CSV format using the "Export CSV" button
- Responsive design works on desktop, tablet, and mobile devices

### Admin Interface (http://localhost:8000/admin/)
- Access data_management > Birth and Death Data to view records
- Read-only display of all records
- Search by year
- Filter by year range
- No editing allowed (data protection)

### Exporting Data
- **From Dashboard**: Click "Export CSV" button to download merged data
- **From Admin**: Use export functionality in admin actions

## Data Model

The `BirthDeathData` model contains:

| Field | Type | Description |
|-------|------|-------------|
| year | IntegerField (PK) | Year of the record (1981-2024) |
| crude_death_rate | FloatField | Deaths per 1,000 population |
| male_deaths | IntegerField | Number of male deaths |
| female_deaths | IntegerField | Number of female deaths |
| crude_birth_rate | FloatField | Births per 1,000 population |
| male_births | IntegerField | Number of male births |
| female_births | IntegerField | Number of female births |

## Data Sources

The application merges data from two CSV files:
1. `Number of Deaths for Different Sexes and Crude Death Rate, 1981-2023 (EN).csv`
2. `Number of Known Births for Different Sexes and Crude Birth Rate 1981-2024(en).csv`

Both files are located in the project root directory.

## Features

### Data Cleaning
- Removes invalid/empty records
- Handles numeric formatting (removes commas)
- Standardizes column names
- Removes duplicate years
- Validates data types

### Data Merging
- Performs full outer join on year field
- Preserves all original columns
- Handles missing values gracefully

### Dashboard Design
- **Color Scheme**: Professional Google-inspired palette
- **Primary Background**: #F9FAFB (Light gray)
- **Accent Color**: #1A73E8 (Google Blue)
- **Text Color**: #1A1A2E (Dark Navy)
- **Layout**: Responsive grid with top banner and centered content
- **Typography**: Clean sans-serif fonts (Roboto, Helvetica, Inter)

### Export Format
CSV files include all fields with proper headers for easy use in spreadsheet applications.

## Development Notes

- **Database**: SQLite (db.sqlite3) - suitable for local development
- **Framework**: Django 6.0.3
- **Python**: 3.13.5
- **Data Processing**: Pandas 3.0.1

## Troubleshooting

### Data Not Loading
1. Verify CSV files are in project root directory
2. Check file encoding (should be UTF-8)
3. Run: `python manage.py load_data` again

### Admin Access Issues
1. Reset admin password:
   ```bash
   python manage.py changepassword admin
   ```

### Template Not Found
1. Ensure templates directory structure exists:
   ```
   dashboard/templates/dashboard/dashboard.html
   ```

### Database Errors
1. Reset database (loses all data):
   ```bash
   rm db.sqlite3
   python manage.py migrate
   python manage.py load_data
   ```

## Future Enhancements

- Add filtering capabilities
- Implement data visualization charts
- Add year-over-year comparisons
- Excel export with formatting
- Data validation reports
- API endpoints for data access

## License

Local development only. Not for production use without additional configuration.

