from django.urls import path
from .views import *
urlpatterns = [
    path('', design_list, name='design_list'),
    path('<int:pk>/', design_detail, name='design_detail'),
    path('add/', add_design, name='add_design'),

]
