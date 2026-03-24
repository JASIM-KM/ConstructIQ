from django.urls import path
from MyApp import views

urlpatterns = [
    path('register/', views.register_api),
    path('engineer/', views.engineer_api),
    path('login/', views.login_api),
    path("add-work/", views.add_engineer_work),
    path("add-work/<int:id>/", views.add_engineer_work),



]
