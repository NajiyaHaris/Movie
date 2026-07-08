from . import views
from django.urls import path

urlpatterns=[
    path('',views.home,name='home'),
    path('movie/<int:movie_id>/',views.detail,name='detail'),
    path('add/',views.add_movie,name='add_movie'),
    path('delete/<int:movie_id>/',views.delete,name='delete'),
    path('update/<int:movie_id>/',views.update,name='update'),
]