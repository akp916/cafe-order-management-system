"""
URL configuration for kafe project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('admin_app.urls')),
    path('',include('user_app.urls')),
    path('home', views.home,name='home'),
    path('',views.index,name='index'),
    path('register',views.register),
    path('login',views.login,name='login'),
    path('logout',views.logout,name='logout'),
    path('queries', views.queries),
    path('menu', views.menu,name='menu'),
    path('profile', views.profile, name='profile'),
    path('update_profile/<int:id>', views.update_profile, name='update_profile'),
    path('add-to-cart/<int:id>', views.add_to_cart, name='add_to_cart'),
    path('cart', views.view_cart, name='view_cart'),
    path('remove-cart/<int:id>', views.remove_from_cart, name='remove_from_cart'),
    path('place-order', views.place_order, name='place_order'),
    path('order-success', views.order_success, name='order_success'),
    path('add-to-wishlist/<int:product_id>', views.add_to_wishlist, name='add_to_wishlist'),
    path('wishlist', views.wishlist, name='wishlist'),
    path('remove-wishlist/<int:id>', views.remove_wishlist, name='remove_wishlist'),
    path('checkout', views.checkout, name='checkout'),
    path('payment-success', views.payment_success, name='payment_success'),
    path('my-orders', views.user_orders, name='user_orders'),
    path('order/<int:order_id>', views.order_detail, name='order_detail'),



]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

