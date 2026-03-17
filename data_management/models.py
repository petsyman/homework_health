from django.db import models


class BirthDeathData(models.Model):
    """Model for merged Birth and Death statistics data"""
    year = models.IntegerField(primary_key=True)

    # Death related fields
    crude_death_rate = models.FloatField(null=True, blank=True)
    male_deaths = models.IntegerField(null=True, blank=True)
    female_deaths = models.IntegerField(null=True, blank=True)

    # Birth related fields
    crude_birth_rate = models.FloatField(null=True, blank=True)
    male_births = models.IntegerField(null=True, blank=True)
    female_births = models.IntegerField(null=True, blank=True)

    class Meta:
        ordering = ['year']
        verbose_name = "Birth and Death Data"
        verbose_name_plural = "Birth and Death Data"

    def __str__(self):
        return f"Year {self.year}"
