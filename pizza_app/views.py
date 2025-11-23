from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from .models import Meal, Order
from .forms import OrderForm
from django.contrib.auth.decorators import login_required




def menu(request):
    meals = Meal.objects.all()
    return render(request, 'menu.html', {'meals': meals})




def meal_detail(request, meal_id):
    meal = get_object_or_404(Meal, id=meal_id)
    return render(request, 'meal_detail.html', {'meal': meal})




@login_required
def create_order(request, meal_id):
    meal = get_object_or_404(Meal, id=meal_id)

    if request.method == 'POST':
        order = Order.objects.create(user=request.user, meal=meal)
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            return redirect('order_summary', order_id=order.id)
    else:
        form = OrderForm()


    return render(request, 'create_order.html', {'meal': meal, 'form': form})




def order_summary(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'order_summary.html', {'order': order})