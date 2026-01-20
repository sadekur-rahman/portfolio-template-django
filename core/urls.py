from django.urls import path
from .views import home, about, contact

urlpatterns = [
    path('', home),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
]
