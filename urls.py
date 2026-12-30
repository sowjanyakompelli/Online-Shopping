
from django.urls import path
from . import views

urlpatterns = [

    path('home/', views.getproducts, name='home'),

    path('register/', views.register, name='register'),

    path('login/', views.user_login, name='login'),

    path('logout/', views.user_logout, name='logout'),

    path('<int:prdno>/', views.product_detail, name='product_detail'),

    path('add-to-cart/<int:prdno>/', views.add_to_cart, name='add_to_cart'),

    path('cart/', views.cart_detail, name='cart_detail'),

    path('remove-from-cart/<int:prdno>/', views.remove_from_cart, name='remove_from_cart'),

    path('checkout/', views.checkout, name='checkout'),
    path('products/', views.products),
    path('products/<int:pk>/', views.modifyproducts),
]
