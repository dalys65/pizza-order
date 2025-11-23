from django.db import models
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    User_types = (
        ('organiser', 'Organiser'),
        ('member', 'Member'),
    )
    username = models.CharField(max_length=128, unique=True)
    user_type = models.CharField(max_length=10, choices=User_types, default='organiser')
    first_name = models.CharField(max_length=40, blank=True)
    last_name = models.CharField(max_length=40, blank=True)

class Topping(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    def __str__(self):
        return self.name


class Meal(models.Model):
    name = models.CharField(max_length=100)
    base_price = models.DecimalField(max_digits=5, decimal_places=2)
    default_toppings = models.ManyToManyField(Topping, blank=True)


    def __str__(self):
        return self.name


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    extra_toppings = models.ManyToManyField(Topping, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"Order {self.id} by {self.user.username}"