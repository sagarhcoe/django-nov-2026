from django.db import models

# Create your models here.
class Blogs(models.Model):

    title = models.CharField(max_length=255)
    sub_title = models.CharField(max_length=500)
    description = models.TextField()

    image = models.ImageField(null=True, blank=True)

    class Meta:
        db_table = "blogs"

    def __str__(self):
        return self.title