from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h1>Rohit IS THE CAPTAIN</h1>')
def viccaptain(request):
    return HttpResponse('<div><h1>Devis is the vice captain</h1>' \
    '<p>he is a good player of the  entire tunament .he has play lots of circket by its time </p></div>')