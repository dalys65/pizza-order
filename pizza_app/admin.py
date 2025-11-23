from django.contrib import admin
from .models import Meal, Topping, Order


admin.site.register(Meal)
admin.site.register(Topping)
admin.site.register(Order)

