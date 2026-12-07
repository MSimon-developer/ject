from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('save/', views.save_credential_view, name='save_credential'),
    path('credentials/', views.credential_list, name='credential_list'),
]
