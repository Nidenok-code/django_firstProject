from django.shortcuts import render ,redirect, get_object_or_404
from .models import Product
from .forms import ProductForm

def index_view(request):
    return render(request, 'index.html', {})

def about_view(request):
    return render(request, 'about.html', {})

def contact_view(request):
    return render(request, 'contact.html', {})

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/get_all.html', {'products': products})

def product_add(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'products/add.html', {'form': form })

def product_edit(request, id):
    product = get_object_or_404(Product,id = id)
    form = ProductForm(request.POST or None, instance = product)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'products/edit.html',{'form': form})

def product_delete(request, id):
    product = get_object_or_404(Product,id = id)
    product.delete()
    return redirect('product_list')