from django.db import models

# Create your models here.
class SiteInfo(models.Model):
    title = models.CharField(max_length=255,verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    logo = models.ImageField(upload_to='logo/',verbose_name="Логотип")
    phone_number = models.CharField(max_length=255,verbose_name="Номер телефона")
    email = models.EmailField(verbose_name="Почта")
    address = models.CharField(max_length=255,verbose_name="Адрес")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Информация о сайте"
        verbose_name_plural = "Информация о сайте"
    
    