from django.shortcuts import render, get_object_or_404
from .models import Product,Category

def home(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()

    category_slug = request.GET.get('category')
    search = request.GET.get('search')

    if category_slug:
        products = products.filter(category__slug=category_slug)

    if search:
        products = products.filter(name__icontains=search)

    context = {
        'products': products,
        'categories': categories,
        'selected_category': category_slug,
        'search': search,
    }

    return render(request, 'home.html', context)



def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)

    return render(request, 'product_detail.html', {
        'product': product
    })