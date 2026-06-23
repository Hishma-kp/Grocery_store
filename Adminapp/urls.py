from django.urls import path
from Adminapp import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login_page/', views.login_page, name='login_page'),
    path('admin_login/', views.admin_login, name='admin_login'),
    path('admin_logout/', views.admin_logout, name='admin_logout'),
    path('add_categories/', views.add_categories, name='add_categories'),
    path('save_category/', views.save_category, name='save_category'),
    path('view_detail/', views.view_detail, name='view_detail'),
    path('edit_category/<int:c_id>/', views.edit_category, name='edit_category'),
    path('delete_category/<int:c_id>/', views.delete_category, name='delete_category'),
    path('update_category/<int:c_id>/', views.update_category, name='update_category'),
    path('add_products/', views.add_products, name='add_products'),
    path('save_products/', views.save_products, name='save_products'),
    path('view_products/', views.view_products, name='view_products'),
    path('delete_product/<int:p_id>/', views.delete_product, name='delete_product'),
    path('edit_product/<int:p_id>/', views.edit_product, name='edit_product'),
    path('update_product/<int:p_id>/', views.update_product, name='update_product'),
    path('contact_details/', views.contact_details, name='contact_details'),
    path('delete_contact/<int:c_id>/', views.delete_contact, name='delete_contact'),
]
