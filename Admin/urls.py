from django.urls import path
from Admin import views
app_name='Admin'
urlpatterns = [
    path('district/', views.district, name='district'),
    path('deletedistrict/<int:did>/', views.deletedistrict, name='deletedistrict'),
    path('place/', views.place, name='place'),
    path('deleteplace/<int:pid>/', views.deleteplace, name='deleteplace'),

    path('userlist/', views.userlist, name='userlist'),
]