from django.contrib.auth.models import User
from django.db import models

class House(models.Model):
    MARKET_CHOICES = [
        ('rent', 'Rent'),
        ('sell', 'Sell')
    ]
    
    TYPE_CHOICES = [
        ('apartment', 'Apartment'),
        ('house', 'House'),
        ('condo', 'Condo'),
        ('villa', 'Villa')
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='houses') 
    market = models.CharField(max_length=10, choices=MARKET_CHOICES, blank=True, null=True)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES, blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    address = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=200, blank=True, null=True)
    size = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    bedrooms = models.IntegerField(blank=True, null=True)
    bathrooms = models.IntegerField(blank=True, null=True)
    photos = models.ImageField(upload_to='photos/', blank=True, null=True)

    def __str__(self):
        return f"{self.address} in {self.city} ({self.market})"

class Appointment(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    date = models.DateField()
    time = models.TimeField()
    address = models.CharField(max_length=100,blank=True, null=True)  
    city = models.CharField(max_length=200, blank=True, null=True)        

    def __str__(self):
        return f"{self.name} - {self.date} {self.time}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    subject = models.CharField(max_length=200)
    message = models.TextField()

    def __str__(self):
        return self.name


class NewsletterSignup(models.Model):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.email
    



