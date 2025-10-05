from django.db import models

# Create your models here.
class Listings(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title


class Booking(models.Model):
    listings = models.ForeignKey(Listings, on_delete=models.CASCADE, related_name='bookings')
    customer_name = models.CharField(max_length=200)
    date = models.DateField()
    guests = models.PositiveBigIntegerField(default=1)

    def __str__(self):
        return f"{self.listings.title} - {self.customer_name}"