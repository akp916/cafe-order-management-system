from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('query_views', views.query_views,name="query_views"),
    path('user_views', views.user_views, name="user_views"),
    path('user_delete/<int:id>', views.user_delete, name="user_delete"),
    path('user_update/<int:id>', views.user_update, name="user_update"),
    path('user_updates/<int:id>', views.user_updates, name="user_updates"),
    path('query_delete/<int:id>', views.query_delete, name='query_delete'),
    path('products', views.product_list, name='product_list'),
    path('products/add', views.product_add, name='product_add'),
    path('products/update/<int:id>', views.product_update, name='product_update'),
    path('products/delete/<int:id>', views.product_delete, name='product_delete'),
    path('orders', views.order_list, name='order_list'),
    path('orders/update/<int:id>', views.order_update_status, name='order_update_status'),
    path('dashboard', views.admin_dashboard, name='admin_dashboard'),



]
