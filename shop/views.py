from django.shortcuts import render, redirect, get_object_or_404
from .models import Product

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products.html', {
        'products': products
    })

def product_detail(request, pk):
    product = get_object_or_404(Product, id=pk)
    return render(request, 'product_detail.html', {
        'product': product
    })

def product_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        price = request.POST.get('price')
        image_url = request.POST.get('image_url')
        Product.objects.create(
            title = title,
            description = description,
            price = price,
            image_url = image_url
        )
        return redirect('products')

    return render(request, 'product_create.html')