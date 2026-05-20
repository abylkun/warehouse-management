from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import F
from .models import Product, Category, Supplier
from transactions.models import Transaction

@login_required
def dashboard(request):
    from django.db.models import Count
    total_products = Product.objects.count()
    total_categories = Category.objects.count()
    low_stock = Product.objects.filter(quantity__lte=F('min_quantity'))
    recent_transactions = Transaction.objects.all()[:5]


    categories_data = Category.objects.annotate(count=Count('product'))
    cat_labels = list(categories_data.values_list('name', flat=True))
    cat_counts = list(categories_data.values_list('count', flat=True))


    from django.utils import timezone
    from datetime import timedelta
    from transactions.models import Transaction as T
    days = []
    income_data = []
    expense_data = []
    for i in range(6, -1, -1):
        day = timezone.now().date() - timedelta(days=i)
        days.append(day.strftime('%d.%m'))
        income_data.append(T.objects.filter(type='income', created_at__date=day).count())
        expense_data.append(T.objects.filter(type='expense', created_at__date=day).count())

    context = {
        'total_products': total_products,
        'total_categories': total_categories,
        'low_stock': low_stock,
        'recent_transactions': recent_transactions,
        'cat_labels': cat_labels,
        'cat_counts': cat_counts,
        'days': days,
        'income_data': income_data,
        'expense_data': expense_data,
    }
    return render(request, 'inventory/dashboard.html', context)

@login_required
def product_list(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    products = Product.objects.all()
    if query:
        products = products.filter(name__icontains=query)
    if category_id:
        products = products.filter(category_id=category_id)
    categories = Category.objects.all()
    return render(request, 'inventory/product_list.html', {
        'products': products,
        'categories': categories,
        'query': query,
    })

@login_required
def product_add(request):
    from .forms import ProductForm
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'inventory/product_form.html', {'form': form, 'title': 'Добавить товар'})

@login_required
def product_edit(request, pk):
    from .forms import ProductForm
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'inventory/product_form.html', {'form': form, 'title': 'Редактировать товар'})

@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    return render(request, 'inventory/product_confirm_delete.html', {'product': product})

@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'inventory/category_list.html', {'categories': categories})

@login_required
def category_add(request):
    from .forms import CategoryForm
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'inventory/category_form.html', {'form': form, 'title': 'Добавить категорию'})

