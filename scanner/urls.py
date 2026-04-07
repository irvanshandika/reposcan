from django.urls import path
from . import views

app_name = 'scanner'

urlpatterns = [
    path('initiate/', views.initiate_scan, name='initiate_scan'),
    path('scanning/', views.scanning_page, name='scanning_page'),
    path('api/start/', views.start_scan_api, name='start_scan_api'),
    path('result/<int:scan_id>/', views.scan_result_detail, name='result'),
    path('history/', views.history, name='history'),
]