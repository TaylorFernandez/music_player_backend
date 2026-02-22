from django.db import models

class AlbumModel(models.Model):
    title = models.CharField(max_length=255)
    artist = models.ManyToManyField('ArtistModel', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title} by {self.artist}"