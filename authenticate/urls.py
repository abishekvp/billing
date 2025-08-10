from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('signin/', views.signin, name='signin'),
    path('forgot-password/', views.signin, name='forgot-password'),
    path('signout/', views.signout, name='signout'),
]