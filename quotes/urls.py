from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('author/<int:author_id>/', views.author_detail, name='author_detail'),
    path('tag/<slug:tag_name>/', views.tag_detail, name='tag_detail'),
    path('top-tags/', views.top_tags, name='top_tags'),
]