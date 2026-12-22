from django.urls import path
from . import views
urlpatterns = [
    path('captain',views.captain, name='captain'),
    path('viccaptain',views.viccaptain, name='viccaptain'),
]