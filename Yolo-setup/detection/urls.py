from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('video_feed/', views.video_feed),
    path('api/get-last-detection/', views.api_get_last_detection),
    path('api/reset-detection/', views.api_reset_detection),
]
