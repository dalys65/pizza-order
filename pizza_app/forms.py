from django import forms
from .models import Order, Topping


class OrderForm(forms.ModelForm):
    extra_toppings = forms.ModelMultipleChoiceField(
        queryset=Topping.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )


    class Meta:
        model = Order
        fields = ['extra_toppings']