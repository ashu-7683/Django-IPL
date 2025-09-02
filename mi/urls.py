from django.urls import path
from mi.views import *
app_name='stst'

urlpatterns=[
    path('captain/',captain,name='captain')
]