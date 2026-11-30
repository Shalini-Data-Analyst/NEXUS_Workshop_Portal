from django.urls import path
from . import views
app_name='registrations'
urlpatterns=[path('register/<int:pk>/',views.register,name='register'),path('cancel/<int:pk>/',views.cancel,name='cancel')]
