from django.urls import path
from rcb.views import *
app_name='something2'

urlpatterns=[
    path('captain/',captain,name='captain')
]