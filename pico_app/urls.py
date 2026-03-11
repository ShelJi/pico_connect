from django.urls import path
from . import views


urlpatterns = [
    path('get-sensor/', views.get_sensor_data),
    path('send-relay/', views.send_sensor_data),
]