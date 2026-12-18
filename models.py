from django.db import models
class Donor(models.Model):
    name = models.CharField(max_length=100)
    age= models.IntegerField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    blood_group = models.CharField(max_length=5)
    city = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10, blank=True)
    is_available = models.BooleanField(default=True)
    def __str__(self):
        return self.name
class EmergencyRequest(models.Model):
    name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=5)
    city = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    units = models.IntegerField()
    contact_phone = models.CharField(max_length=15)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name    
