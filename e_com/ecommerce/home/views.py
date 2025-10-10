from django.shortcuts import render

def landing_page(request):
    products = [
        {'name': 'Product 1', 'image': 'images/product1.jpg'},
        {'name': 'Product 2', 'image': 'images/product2.jpg'},
        {'name': 'Product 3', 'image': 'images/product3.jpg'},
        {'name': 'Product 4', 'image': 'images/product4.jpg'},
        {'name': 'Product 5', 'image': 'images/product5.jpg'},
        {'name': 'Product 6', 'image': 'images/product6.jpg'},
    ]
    return render(request, 'landing.html', {'products': products})