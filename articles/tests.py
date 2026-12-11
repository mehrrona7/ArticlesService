from django.test import TestCase
from django.urls import reverse
from .models import Article


class ArticleTests(TestCase):
    def test_create_and_update(self):
        response = self.client.post(reverse('articles:article_create'), {'title': 'Казань', 'content': 'Путеводитель'})
        self.assertEqual(response.status_code, 302)
        article = Article.objects.get(title='Казань')
        response = self.client.post(reverse('articles:article_edit', args=[article.pk]), {'title': 'Казань 2', 'content': 'Новый текст'})
        self.assertEqual(response.status_code, 302)
        article.refresh_from_db()
        self.assertEqual(article.title, 'Казань 2')

    def test_api(self):
        response = self.client.post(reverse('articles:article_api'), {'title': 'Душанбе', 'content': 'Город'}, content_type='application/json')
        self.assertEqual(response.status_code, 201)
        url = reverse('articles:article_detail_api', args=[response.json()['id']])
        self.assertEqual(self.client.get(url).status_code, 200)
        response = self.client.patch(url, {'title': 'Душанбе 2'}, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['title'], 'Душанбе 2')

    def test_pages(self):
        article = Article.objects.create(title='Тест', content='Текст')
        for path in ['/', '/articles/', '/articles/create/', f'/articles/{article.pk}/edit/']:
            self.assertIn(self.client.get(path).status_code, [200, 302])
        self.assertContains(self.client.get('/articles/'), 'Тест')
        self.assertEqual(self.client.put(f'/api/articles/{article.pk}/', {'title':'Обновлено','content':'Текст'}, content_type='application/json').status_code, 200)
