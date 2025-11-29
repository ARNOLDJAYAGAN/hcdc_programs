from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_page, name='main_page'),
    path('cet/', views.cet_page, name='cet_page'),
    path('sbme/', views.sbme_page, name='sbme_page'),
    path('ste/', views.ste_page, name='ste_page'),
    path('husocom/', views.husocom_page, name='husocom_page'),
    path('bsmt/', views.bsmt_page, name='bsmt_page'),
    path('ccje/', views.ccje_page, name='ccje_page'),
]