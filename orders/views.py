from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Order, OrderItem
from .forms import CheckoutForm
from cart.models import Cart


@login_required
def checkout(request):

    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items.exists():
        return redirect('cart')

    total = sum(item.total_price() for item in cart_items)

    if request.method == "POST":

        form = CheckoutForm(request.POST)

        if form.is_valid():

            order = form.save(commit=False)
            order.user = request.user
            order.total_amount = total
            order.save()

            for item in cart_items:

                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    price=item.product.price
                )

            cart_items.delete()

            return redirect('order_success')

    else:
        form = CheckoutForm()

    return render(request, 'checkout.html', {
        'form': form,
        'cart_items': cart_items,
        'total': total
    })


@login_required
def order_success(request):
    return render(request, 'order_success.html')


@login_required
def my_orders(request):

    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'my_orders.html', {
        'orders': orders
    })
