from django.urls import path
from webapp import views

urlpatterns = [
    path('index/', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('product/', views.product, name='product'),
    path('fil_product/<cat_name>/', views.fil_product, name='fil_product'),
    path('contact/', views.contact, name='contact'),
    path('save_contact/', views.save_contact, name='save_contact'),
    path('single_product/<int:pro_id>/', views.single_product, name='single_product'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('user_register', views.user_register, name='user_register'),
    path('save_register', views.save_register, name='save_register'),
    path('user_login', views.user_login, name='user_login'),
    path('user_logout', views.user_logout, name='user_logout'),
    path('privacy', views.privacy, name='privacy'),
    path('terms', views.terms, name='terms'),
    path('return_policy', views.return_policy, name='return_policy'),
    path('fact', views.fact, name='fact'),

]
