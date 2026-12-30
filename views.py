from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import products as Product
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login ,logout
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view
from .serializer import prdSerializer
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK,\
HTTP_201_CREATED,HTTP_400_BAD_REQUEST

# Create your views here.
def getproducts(request):
    if request.method=='GET':
        prd_qs=Product.objects.all()
        return render(request,'products/view.html',{'products':prd_qs})
def product_detail(request,prdno):
    prd=get_object_or_404(Product,prdno=prdno)   
    return render(request,'products/detail.html',{'prd':prd})  
def register(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'products/register.html', {
                'error': 'Username already exists'
            })

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect('login')

    return render(request, 'products/register.html')


# Login
def user_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        return render(request, 'products/login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'products/login.html')


# Home
@login_required(login_url='login')
def getproducts(request):

    prd_qs = Product.objects.all()

    return render(request, 'products/view.html', {
        'products': prd_qs
    })


# Product Details
@login_required(login_url='login')
def product_detail(request, prdno):

    prd = get_object_or_404(Product, prdno=prdno)

    return render(request, 'products/detail.html', {
        'prd': prd
    })


# Add to Cart
@login_required(login_url='login')
def add_to_cart(request, prdno):

    prd = get_object_or_404(Product, prdno=prdno)

    cart = request.session.get('cart', {})

    prd_id = str(prdno)

    if prd_id in cart:
        cart[prd_id] += 1
    else:
        cart[prd_id] = 1

    request.session['cart'] = cart

    return redirect('cart_detail')


# Cart Details
@login_required(login_url='login')
def cart_detail(request):

    cart = request.session.get('cart', {})

    cart_items = []

    for prd_id, quantity in cart.items():

        prd = get_object_or_404(Product, prdno=int(prd_id))

        item_total = prd.price * quantity

        cart_items.append({
            'product': prd,
            'quantity': quantity,
            'total': item_total
        })

    return render(request, 'products/cart.html', {
        'cart_items': cart_items
    })


# Remove from Cart
@login_required(login_url='login')
def remove_from_cart(request, prdno):

    if request.method == 'POST':

        cart = request.session.get('cart', {})

        prd_id = str(prdno)

        if prd_id in cart:
            del cart[prd_id]

        request.session['cart'] = cart

    return redirect('cart_detail')


# Checkout

@login_required(login_url='login')
def checkout(request):

    cart = request.session.get('cart', {})

    cart_items = []
    total = 0

    for prd_id, quantity in cart.items():

        prd = get_object_or_404(Product, prdno=int(prd_id))

        item_total = prd.price * quantity

        cart_items.append({
            'product': prd,
            'quantity': quantity,
            'total': item_total
        })

        total += item_total

    if not cart_items:
        return render(request, 'products/checkout.html', {
            'cart_items': [],
            'total': 0,
            'message': 'Your cart is empty!'
        })

    # Clear cart after calculating bill
    request.session['cart'] = {}

    return render(request, 'products/checkout.html', {
        'cart_items': cart_items,
        'total': total,
        'message': 'Order placed successfully!'
    })


# Logout
def user_logout(request):

    logout(request)

    return redirect('login')
@api_view (['GET','POST'])
def products(request):
    if request.method=='GET':
        products_qs=Product.objects.all()
        s_obj=prdSerializer(products_qs,many=True)
        return Response(s_obj.data,status=HTTP_200_OK)
    if request.method=='POST':
        s_obj=prdSerializer(data=request.data)
        
        if s_obj.is_valid()==True:
            s_obj.save()
            return Response(status=HTTP_201_CREATED)
        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)
@api_view(['GET','PUT','DELETE'])
def modifyproducts(request,pk):
    if request.method=='GET':
        prd=get_object_or_404(Product,pk=pk)
        s_obj=prdSerializer(prd)
        return Response(s_obj.data,HTTP_200_OK)
    if request.method=='PUT':
        prd=get_object_or_404(Product,pk=pk)
        s_obj=prdSerializer(prd,data=request.data,partial=True)
        if s_obj.is_valid()==True:
            s_obj.save()
            return Response(s_obj.data,status=HTTP_200_OK)
        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)
    if request.method=='DELETE':
        prd=get_object_or_404(Product,pk=pk)
        prd.delete()
        return Response(status=HTTP_200_OK)
    
            
            



