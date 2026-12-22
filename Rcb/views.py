from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h1>Virat IS THE CAPTAIN</h1>')
def viccaptain(request):
    return HttpResponse('<div><h1>ABDis the vice captain</h1>' '</br>' \
    '<p>AB de Villiers (Abraham Benjamin de Villiers) is a retired South African cricketer widely nicknamed "Mr. 360" for his ability to hit to every part of the ground. He played international cricket for South Africa from 2004 to 2018, retired from all professional cricket in late 2021, and was inducted into the ICC Cricket Hall of Fame in October 2024 ➕😊👌👍</p> </div>')
# Create your views here.
