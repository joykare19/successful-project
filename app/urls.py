from django.urls
from . import views

urlpatterns = [
    path('', views.index, name="index"),
    path('insert', views.insertData, name="insert"),
    path('update/<id>', views.updateData, name="update"),



]