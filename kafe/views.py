from django.shortcuts import render,redirect,get_object_or_404
from .models import Product, Order, OrderItem, user_data,Wishlist,query_detail
from django.contrib import messages

from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse



def index(request):
    return render(request, 'index.html')


def home(request):
    return render(request,'index.html')





def menu(request):
    products = Product.objects.all()
    return render(request, 'menu.html', {'products': products})



def register(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        password=request.POST.get('password')
        address=request.POST.get('address')
        user_datas=user_data(address=address,name=name,email=email,phone=phone,password=password)
        user_datas.save()
    
    return render(request,'register.html')


def login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

 
        if email == 'admin@gmail.com' and password == 'admin':
            request.session['email'] = email
            request.session['admin'] = True
            
            messages.success(request, "Admin login successful")
            return redirect('index')

        try:
            user = user_data.objects.get(email=email)
            if user.password == password:
                request.session['uid'] = user.id
                request.session['uname'] = user.name
                request.session['uemail'] = user.email
                request.session['user'] = True
                data=user_data.objects.all()
                messages.success(request, "User login successful")
                return redirect('index')
            else:
                messages.error(request, "Incorrect password")
                return render(request, 'login.html')

        except user_data.DoesNotExist:
            messages.error(request, "No user found with this email")
            return render(request, 'login.html')

    return render(request, 'login.html')


def logout(request):
    request.session.flush()  
    return redirect('index')



def queries(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        user_data=query_detail(name=name,email=email,subject=subject,message=message)
        user_data.save()    
        
    return render(request,'index.html')



def profile(request):

    user_id = request.session.get('uid')
    user_obj = user_data.objects.get(id=user_id)

    return render(request, 'profile.html', {'user': user_obj})


def update_profile(request, id):

    user_obj = user_data.objects.get(id=id)

    if request.method == "POST":
        user_obj.name = request.POST.get('name')
        user_obj.email = request.POST.get('email')
        user_obj.phone = request.POST.get('phone')
        user_obj.password = request.POST.get('password')
        user_obj.address = request.POST.get('address')
        user_obj.save()
        return redirect('profile')

    return render(request, 'update_profile.html', {'user': user_obj})

def add_to_cart(request, id):
    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)] += 1
    else:
        cart[str(id)] = 1

    request.session['cart'] = cart
    return redirect('menu')

def view_cart(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for pid, qty in cart.items():
        product = Product.objects.get(id=pid)
        product.qty = qty
        product.subtotal = product.price * qty
        total += product.subtotal
        products.append(product)

    return render(request, 'cart.html', {'products': products, 'total': total})

def remove_from_cart(request, id):
    cart = request.session.get('cart', {})
    cart.pop(str(id), None)
    request.session['cart'] = cart
    return redirect('view_cart')

def place_order(request):
    cart = request.session.get('cart', {})
    user_id = request.session.get('uid')

    if not cart or not user_id:
        return redirect('menu')

    user = user_data.objects.get(id=user_id)
    order = Order.objects.create(user=user)

    total = 0
    for pid, qty in cart.items():
        product = Product.objects.get(id=pid)
        OrderItem.objects.create(order=order, product=product, quantity=qty)
        total += product.price * qty

    order.total_amount = total
    order.save()

    request.session['cart'] = {}
    return redirect('order_success')

def view_cart(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for pid, qty in cart.items():
        product = Product.objects.get(id=pid)
        product.qty = qty
        product.subtotal = product.price * qty
        total += product.subtotal
        products.append(product)

    return render(request, 'cart.html', {'products': products, 'total': total})


def remove_from_cart(request, id):
    cart = request.session.get('cart', {})
    cart.pop(str(id), None)
    request.session['cart'] = cart
    return redirect('view_cart')

def place_order(request):
    cart = request.session.get('cart', {})
    user_id = request.session.get('uid')

    if not cart or not user_id:
        return redirect('menu')

    user = user_data.objects.get(id=user_id)
    order = Order.objects.create(user=user)

    total = 0
    for pid, qty in cart.items():
        product = Product.objects.get(id=pid)
        OrderItem.objects.create(order=order, product=product, quantity=qty)
        total += product.price * qty

    order.total_amount = total
    order.save()

    request.session['cart'] = {}
    return redirect('order_success')


def order_success(request):
    return render(request, 'order_success.html')


def add_to_wishlist(request, product_id):
    if not request.session.get('user'):
        return redirect('login')

    user_id = request.session.get('uid')
    user = user_data.objects.get(id=user_id)
    product = get_object_or_404(Product, id=product_id)

    Wishlist.objects.get_or_create(user=user, product=product)
    return redirect('menu')


def wishlist(request):
    if not request.session.get('user'):
        return redirect('login')

    user_id = request.session.get('uid')
    items = Wishlist.objects.filter(user_id=user_id)

    return render(request, 'wishlist.html', {'items': items})


def remove_wishlist(request, id):
    item = get_object_or_404(Wishlist, id=id)
    item.delete()
    return redirect('wishlist')




def checkout(request):
    user_id = request.session.get('uid')
    if not user_id:
        return redirect('login')

    cart_items = request.session.get('cart', [])
    if not cart_items:
        return redirect('menu')


    total_amount = 0
    for item in cart_items:
        total_amount += item['price'] * item['quantity']

    amount_paise = int(total_amount * 100)


    razorpay_order = client.order.create(dict(amount=amount_paise,
                                              currency='INR',
                                              payment_capture='1'))

    context = {
        'cart_items': cart_items,
        'total_amount': total_amount,
        'razorpay_order_id': razorpay_order['id'],
        'razorpay_key_id': settings.RAZORPAY_KEY_ID,
        'user_id': user_id,
    }
    return render(request, 'checkout.html', context)




@csrf_exempt
def payment_success(request):
    if request.method == "POST":
        razorpay_payment_id = request.POST.get('razorpay_payment_id')
        razorpay_order_id = request.POST.get('razorpay_order_id')
        razorpay_signature = request.POST.get('razorpay_signature')

  
        user_id = request.session.get('uid')
        user = user_data.objects.get(id=user_id)
        order = Order.objects.create(user_id=user.id, status='Paid')
  
        request.session['cart'] = []

        return redirect('order_confirmation')
    
    
def user_orders(request):
    user_id = request.session.get('uid')
    if not user_id:
        return redirect('login')

    orders = Order.objects.filter(user_id=user_id).order_by('-created_at').prefetch_related('orderitem_set__product')

    # Pre-calculate subtotal for each order and total amount
    orders_data = []
    for order in orders:
        order_items = []
        total = 0
        for item in order.orderitem_set.all():
            subtotal = item.quantity * item.product.price
            total += subtotal
            order_items.append({
                'product_name': item.product.name,
                'quantity': item.quantity,
                'price': item.product.price,
                'subtotal': subtotal
            })
        orders_data.append({
            'order': order,
            'items': order_items,
            'total': total
        })

    return render(request, 'user_orders.html', {'orders_data': orders_data})

def order_detail(request, order_id):
    user_id = request.session.get('uid')
    if not user_id:
        return redirect('login')

    order = Order.objects.filter(id=order_id, user_id=user_id).prefetch_related('orderitem_set__product').first()
    if not order:
        return redirect('user_orders')

    # Calculate subtotal and total
    items_data = []
    total_amount = 0
    for item in order.orderitem_set.all():
        subtotal = item.quantity * item.product.price
        total_amount += subtotal
        items_data.append({
            'product_name': item.product.name,
            'quantity': item.quantity,
            'price': item.product.price,
            'subtotal': subtotal
        })

    context = {
        'order': order,
        'items': items_data,
        'total': total_amount
    }

    return render(request, 'order_detail.html', context)
