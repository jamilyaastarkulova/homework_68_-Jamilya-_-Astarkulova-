from django.urls import path
from webapp.views import ArticleLikeView, CommentLikeView, IndexView, ArticleCreateView, ArticleView, ArticleUpdateView, ArticleDeleteView, \
    CommentCreateView, CommentUpdateView, CommentDeleteView

app_name = 'webapp'

urlpatterns = [
    path('', IndexView.as_view(), name='article_list'),
    path('article/add/', ArticleCreateView.as_view(), name='article_create'),
    path('article/<int:pk>/', ArticleView.as_view(), name='article_view'),
    path('article/<int:pk>/update/', ArticleUpdateView.as_view(), name='article_update'),
    path('article/<int:pk>/delete/', ArticleDeleteView.as_view(), name='article_delete'),
    path('article/<int:pk>/comment/add/', CommentCreateView.as_view(), name='comment_create'),
    path("comment/<int:pk>/update/", CommentUpdateView.as_view(), name="comment_update"),
    path("comment/<int:pk>/delete/", CommentDeleteView.as_view(), name="comment_delete"),
    path("article/<int:pk>/like_article/", ArticleLikeView.as_view(), name="like_article"),
    path("article/<int:pk>/like_comment/", CommentLikeView.as_view(), name="like_comment")
]
