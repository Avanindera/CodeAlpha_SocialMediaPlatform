from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    path('create-post/', views.create_post, name='create_post'),
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),
    path('toggle-like/<int:post_id>/', views.toggle_like, name='toggle_like'),
    path('toggle-follow/<str:username>/', views.toggle_follow, name='toggle_follow'),
    path('signup/', views.signup_view, name='signup'),
]
