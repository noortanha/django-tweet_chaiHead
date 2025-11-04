
from django.urls import path
from . import views


urlpatterns = [
   path('', views.home, name='home'),
   path('tweets/', views.tweet_list, name='tweet_list'),
   path('create_tweet/', views.create_tweet, name='create_tweet'),
   path('<int:tweet_id>/edit_tweet/', views.edit_tweet, name='edit_tweet'),
   path('<int:tweet_id>/delete_tweet/', views.delete_tweet, name='delete_tweet'),
   path('register/', views.register, name='register'),
   path('profile/', views.profile, name='profile'),
   path('edit_profile/', views.edit_profile, name='edit_profile'),
   path('my_tweets/', views.my_tweets, name='my_tweets'),
   path('search/', views.search_users, name='search_users'),

   path('profile/<str:username>/', views.profile_view, name='profile_view'),



]

