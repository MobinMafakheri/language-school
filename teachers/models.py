from django.db import models

# Create your models here.
class  Teacher(models.Model):
    full_name=models.CharField(max_length=100)
    language=models.CharField(max_length=60)
    degree=models.CharField(max_length=255)
    experience=models.CharField(max_length=100)
    short_bio=models.TextField()
    image = models.ImageField(upload_to='teachers/',
                                  blank=True,
                                  null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    is_featured = models.BooleanField(default=False)
    
    def  __str__(self):
        return self.full_name