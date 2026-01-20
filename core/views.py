from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return HttpResponse("Home Page 🚀")

def about(request):
    return render(request, 'core/about.html')

def contact(request):
    return render(request, 'core/contact.html')
