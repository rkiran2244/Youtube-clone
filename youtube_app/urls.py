from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('video/<int:video_id>/', views.video_detail, name='video_detail'),
    path('subscribe/<int:channel_id>/', views.subscribe, name='subscribe'),
    path('upload/', views.upload_video, name='upload_video'),
]