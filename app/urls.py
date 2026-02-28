from django.urls import path
from .views import index, video

urlpatterns = [
    path('', video, name='video'),
    path('home/', index, name='index')
]