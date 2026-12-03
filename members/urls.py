from django.urls import path
from . import views
from .views import newsletter_signup_view

urlpatterns = [
    path('', views.index_view, name="index"),  
    path('appointment/<int:house_id>/', views.appointment, name='appointment'),
    path('newsletter-signup/', newsletter_signup_view, name='newsletter_signup'),
    path('about/', views.about_view, name="about"),
    path('property/', views.property_view, name="property"),
    path('contact/', views.contact_view, name="contact"),
    path('appointment/', views.appointment_view, name="appointment"),
    path('login/', views.login_user, name="login"),
    path('logout/', views.logout_view, name='logout'),
    path('homepage/', views.homepage_view, name="homepage"), 
    path('add_house/', views.add_house, name="add_house"),
    path('update_house/<int:house_id>/', views.update_house, name="update_house"),
    path('delete_house/<int:house_id>/', views.delete_house, name="delete_house"),
]
