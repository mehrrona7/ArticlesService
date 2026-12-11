from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateAPIView
from .models import Article
from .serializers import ArticleSerializer


class ArticleListView(ListView):
    model = Article
    template_name = 'articles/article_list.html'
    context_object_name = 'articles'


class ArticleCreateView(CreateView):
    model = Article
    fields = ['title', 'content']
    template_name = 'articles/article_form.html'
    success_url = reverse_lazy('articles:article_list')


class ArticleUpdateView(UpdateView):
    model = Article
    fields = ['title', 'content']
    template_name = 'articles/article_form.html'
    success_url = reverse_lazy('articles:article_list')


class ArticleAPI(ListCreateAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer


class ArticleDetailAPI(RetrieveUpdateAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
