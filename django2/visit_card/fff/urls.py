from django.urls import path
from .views import home, legends, teams

urlpatterns = [
   
path('', home, name='home'),
path('legends/', legends, name='legends'),
path('teams/', teams, name='teams'),
]