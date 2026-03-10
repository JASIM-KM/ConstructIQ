from django.urls import path
from AdminApp import views

urlpatterns = [
    path('admin-login-page/', views.admin_login_page),
    path('users_page/', views.users_page,name="users_page"),
    path('engineers/pending/', views.pending_engineers, name='pending_engineers'),
    path('engineers/approved/', views.approved_engineers, name='approved_engineers'),
    path('engineers/rejected/', views.rejected_engineers, name='rejected_engineers'),
    path('engineer/approve/<int:id>/', views.approve_engineer, name='approve_engineer'),
    path('engineer/reject/<int:id>/', views.reject_engineer, name='reject_engineer'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path("delete-engineer/<int:id>/", views.delete_engineer, name="delete_engineer"),
    

    path("productcategories/", views.productcategory_list, name="productcategory_list"),
    path("productcategory-delete/<int:id>/", views.productcategory_delete, name="productcategory_delete"),
    path("product-edit/<int:id>/", views.product_edit, name="product_edit"),

    path("products/", views.product_list, name="product_list"),
    path("product-add/", views.product_add, name="product_add"),
    path("product-delete/<int:id>/", views.product_delete, name="product_delete"),
    path("product-edit/<int:id>/", views.product_edit, name="product_edit"),

    path("features/", views.housefeature_list, name="housefeature_list"),
    path("feature-delete/<int:id>/", views.housefeature_delete, name="housefeature_delete"),

    path("house-categories/", views.house_category_list, name="house_category_list"),
    path("house-category-edit/<int:id>/", views.house_category_edit, name="house_category_edit"),
    path("house-category-delete/<int:id>/", views.house_category_delete, name="house_category_delete"),

    



]
