from django.urls import path
from User import views
app_name='User'

urlpatterns = [
    path('home/', views.home, name='home'),
    path('profile/', views.profile, name='profile'),
    path('change_password/', views.change_password, name='change_password'),
    path('editprofile/', views.editprofile, name='editprofile'),
]
