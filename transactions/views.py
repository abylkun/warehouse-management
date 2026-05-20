from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Transaction
from inventory.models import Product
from django import forms

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['type', 'quantity', 'comment']
        widgets = {
            'type': forms.Select(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

@login_required
def transaction_list(request):
    transactions = Transaction.objects.all()
    return render(request, 'transactions/transaction_list.html', {'transactions': transactions})

@login_required
def transaction_add(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.product = product
            transaction.user = request.user
            if transaction.type == 'income':
                product.quantity += transaction.quantity
            else:
                product.quantity -= transaction.quantity
            product.save()
            transaction.save()
            return redirect('product_list')
    else:
        form = TransactionForm()
    return render(request, 'transactions/transaction_form.html', {
        'form': form,
        'product': product
    })