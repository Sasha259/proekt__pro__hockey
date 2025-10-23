from django.shortcuts import render


def home(request):
    return render(request, 'hockey/home.html')

def legends(request):
    return render(request, 'hockey/legends.html')

def teams(request):
    return render(request, 'hockey/teams.html')
