from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    full_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.username

class Transport(models.Model):
    TYPE_CHOICES = (
        ('boat', 'Катер'),
        ('liner', 'Круизный лайнер'),
        ('yaht', 'Яхта')
    )
    name = models.CharField(max_length=100)
    transport_type = models.CharField(max_length=30, choices=TYPE_CHOICES)
    image = models.ImageField(upload_to='transports/', blank=True, null=True)

    def __str__(self):
        return self.name

class Application(models.Model):
    STATUS_CHOICES = (
        ('new', 'Новая'),
        ('confirmed', 'Подтверждена'), 
        ('complated', 'Выполнена')
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    transport = models.ForeignKey(Transport, on_delete=models.CASCADE)
    start_date = models.DateField(verbose_name='Дата начала')
    payment_method = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    review = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Заявка №{self.id} - {self.user.full_name} - {self.transport.name}"