from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h1>MSD IS THE CAPTAIN</h1>')
def viccaptain(request):
    return HttpResponse('<h1>Devis is the vice captain</h1>')