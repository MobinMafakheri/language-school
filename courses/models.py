from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=155)

    language = models.CharField(max_length=60)
    language_slug = models.SlugField(max_length=60)

    level = models.CharField(max_length=60)
    level_slug = models.SlugField(max_length=60)

    short_description = models.TextField()

    duration = models.CharField(max_length=100)
    sessions = models.PositiveIntegerField()

    image = models.ImageField(upload_to='courses/',blank=True,null = True)

    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

