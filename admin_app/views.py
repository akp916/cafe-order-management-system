from django.shortcuts import render, redirect, get_object_or_404
from kafe.models import query_detail, user_data,Product,Order, OrderItem
from django.db.models import Sum, F, ExpressionWrapper, DecimalField
from django.db.models.functions import TruncDate



def query_views(request):
    data = query_detail.objects.all()
    return render(request, 'query_list.html', {'response': data})

def user_views(request):
    data = user_data.objects.all()
    return render(request, 'users.html', {'user': data})

def user_delete(request, id):
    user_obj = get_object_or_404(user_data, pk=id)
    user_obj.delete()
    return redirect('user_views')

def user_update(request, id):
    user_upd = get_object_or_404(user_data, pk=id)
    return render(request, 'user_update.html', {'userup': user_upd})

def user_updates(request, id):
    user_upd = get_object_or_404(user_data, pk=id)

    if request.method == "POST":
        user_upd.name = request.POST.get('name')
        user_upd.email = request.POST.get('email')
        user_upd.phone = request.POST.get('phone')
        user_upd.address = request.POST.get('address')

        password = request.POST.get('password')

        # If password is empty, keep old one
        if password:
            user_upd.password = password

        user_upd.save()

        return redirect('user_views')

    return render(request, 'user_update.html', {'userup': user_upd})

def query_delete(request, id):
    query = get_object_or_404(query_detail, pk=id)
    query.delete()
    return redirect('query_views')

def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})

# Add a new product
def product_add(request):
    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')
        image = request.FILES.get('image')
        Product.objects.create(
            name=name,
            description=description,
            price=price,
            quantity=quantity,
            image=image
        )
        return redirect('product_list')
    return render(request, 'product_add.html')

# Update an existing product
def product_update(request, id):
    product = get_object_or_404(Product, pk=id)
    if request.method == "POST":
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        product.price = request.POST.get('price')
        product.quantity = request.POST.get('quantity')
        if 'image' in request.FILES:
            product.image = request.FILES['image']
        product.save()
        return redirect('product_list')
    return render(request, 'product_update.html', {'product': product})

# Delete a product
def product_delete(request, id):
    product = get_object_or_404(Product, pk=id)
    product.delete()
    return redirect('product_list')





def order_list(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'order_list.html', {'orders': orders})


def order_update_status(request, id):
    order = get_object_or_404(Order, pk=id)
    if request.method == "POST":
        order.status = request.POST.get('status')
        order.save()
        return redirect('order_list')
    return render(request, 'order_update.html', {'order': order})





def admin_dashboard(request):

    if not request.session.get('admin'):
        return redirect('login')

    total_products = Product.objects.count()
    total_users = user_data.objects.count()
    total_orders = Order.objects.count()

    # TOTAL SALES = sum(quantity * product.price)
    total_sales = OrderItem.objects.aggregate(
        total=Sum(
            ExpressionWrapper(
                F('quantity') * F('product__price'),
                output_field=DecimalField()
            )
        )
    )['total'] or 0

    # SALES PER DAY (using Order.created_at)
    sales_qs = (
        OrderItem.objects
        .annotate(date=TruncDate('order__created_at'))
        .values('date')
        .annotate(
            total=Sum(
                ExpressionWrapper(
                    F('quantity') * F('product__price'),
                    output_field=DecimalField()
                )
            )
        )
        .order_by('date')
    )

    sales_labels = [str(i['date']) for i in sales_qs]
    sales_values = [float(i['total']) for i in sales_qs]

    # RECENT ORDERS (NO user assumption)
    recent_orders = Order.objects.order_by('-created_at')[:5]

    context = {
        'total_products': total_products,
        'total_users': total_users,
        'total_orders': total_orders,
        'total_sales': total_sales,
        'sales_labels': sales_labels,
        'sales_values': sales_values,
        'recent_orders': recent_orders,
    }

    return render(request, 'admin_dashboard.html', context)


