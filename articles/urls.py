from django.urls import path
from .views import (ArticleListView, ArticleCreateView, ArticleUpdateView,
                    ArticleAPI, ArticleDetailAPI)

app_name = 'articles'

urlpatterns = [
    path('articles/', ArticleListView.as_view(), name='article_list'),
    path('articles/create/', ArticleCreateView.as_view(), name='article_create'),
    path('articles/<int:pk>/edit/', ArticleUpdateView.as_view(), name='article_edit'),
    path('api/articles/', ArticleAPI.as_view(), name='article_api'),
    path('api/articles/<int:pk>/', ArticleDetailAPI.as_view(), name='article_detail_api'),
]
