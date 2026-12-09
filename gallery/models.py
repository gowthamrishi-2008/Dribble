from django.db import models

class DesignShot(models.Model):
    title = models.CharField(max_length=120)
    designer = models.CharField(max_length=80)
    image_url = models.URLField()
    likes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title