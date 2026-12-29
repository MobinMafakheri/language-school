from django.db import models

# Create your models here.
class Book(models.Model):
    LANGUAGE_CHOICES = [
        ('english', 'انگلیسی'),
        ('german', 'آلمانی'),
        ('french', 'فرانسه'),
        ('turkish', 'ترکی'),
    ]
    LEVEL_CHOICES = [
        ('beginner', 'مبتدی'),
        ('intermediate', 'متوسط'),
        ('advanced', 'پیشرفته'),
    ]

    title = models.CharField(max_length=200, verbose_name='عنوان کتاب')
    author = models.CharField(max_length=150, verbose_name='نویسنده')
    publisher = models.CharField(max_length=150, blank=True, verbose_name='ناشر')
    language = models.CharField(max_length=20, choices=LANGUAGE_CHOICES, verbose_name='زبان')
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, verbose_name='سطح')
    price = models.PositiveIntegerField(verbose_name='قیمت (تومان)')
    short_description = models.TextField(verbose_name='توضیح کوتاه')
    description = models.TextField(blank=True, verbose_name='توضیحات کامل')
    image = models.ImageField(upload_to='books/', blank=True, null=True, verbose_name='تصویر جلد')
    is_available = models.BooleanField(default=True, verbose_name='موجود')

    class Meta:
        verbose_name = 'کتاب'
        verbose_name_plural = 'کتاب‌ها'
        ordering = ['-id']

    def __str__(self):
        return f"{self.title} ({self.language})"