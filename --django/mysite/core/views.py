# Create your views here.
# from django.http import HttpResponse
from django.shortcuts import render
import requests

# def home(request):
#     return HttpResponse("Hello, Dhajman Radha Radha Radha Govinda.")
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')
def contact(request):
    return render(request, 'contact.html')
def clints(request):
    return render(request, 'clints.html')

def home(request):
    url = "https://jsonplaceholder.typicode.com/posts"

    response = requests.get(url)

    if response.status_code == 200:
        posts = response.json()
    else:
        posts = []

    return render(request, 'home.html', {'posts': posts})