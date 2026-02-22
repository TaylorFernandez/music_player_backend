from django.db import models

class ArtistModel(models.Model):
    name = models.CharField(max_length=255. null=False)
    description = models.CharField(max_length=1000, blank=True, null=True)

    def __str__(self):
        return f"{self.name}"