from django.shortcuts import render

def index(request):
    return render(request, 'app/index.html')

def video(request):
    return render(request, 'app/video.html')
