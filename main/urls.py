from django.urls import path
from .views import (
    HomeView,             # 👈 add this import
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeleteView,
    AboutView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),  # 👈 now your base/home page shows first
    path('about/', AboutView.as_view(), name='about'),

    # CRUD for posts
    path('posts/', PostListView.as_view(), name='post-list'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('posts/new/', PostCreateView.as_view(), name='post-create'),
    path('posts/<int:pk>/edit/', PostUpdateView.as_view(), name='post-update'),
    path('posts/<int:pk>/delete/', PostDeleteView.as_view(), name='post-delete'),
]
