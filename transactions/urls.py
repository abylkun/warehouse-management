from django.urls import path
from . import views

urlpatterns = [
    path('', views.transaction_list, name='transaction_list'),
    path('add/<int:product_id>/', views.transaction_add, name='transaction_add'),
]