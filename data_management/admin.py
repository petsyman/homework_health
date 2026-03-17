from django.contrib import admin
from .models import BirthDeathData


@admin.register(BirthDeathData)
class BirthDeathDataAdmin(admin.ModelAdmin):
    list_display = (
        'year',
        'crude_death_rate',
        'male_deaths',
        'female_deaths',
        'crude_birth_rate',
        'male_births',
        'female_births',
    )

    list_filter = ('year',)
    search_fields = ('year',)

    readonly_fields = (
        'year',
        'crude_death_rate',
        'male_deaths',
        'female_deaths',
        'crude_birth_rate',
        'male_births',
        'female_births',
    )

    fieldsets = (
        ('Year', {
            'fields': ('year',)
        }),
        ('Death Statistics', {
            'fields': ('crude_death_rate', 'male_deaths', 'female_deaths')
        }),
        ('Birth Statistics', {
            'fields': ('crude_birth_rate', 'male_births', 'female_births')
        }),
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False

