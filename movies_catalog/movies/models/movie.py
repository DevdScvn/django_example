from django.db import models


class Movie(models.Model):

    title = models.CharField(max_length=255, db_index=True)
    description = models.TextField(blank=True, null=False)
    release_date = models.DateField(blank=True, null=True)
    duration = models.PositiveIntegerField(blank=True, null=True)

    class Meta:
        ordering = ("id",)

    def __str__(self) -> str:
        return self.title
