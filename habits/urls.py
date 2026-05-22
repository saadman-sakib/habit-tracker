from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('score/', views.score, name='score'),
    path('habits/', views.habits_page, name='habits'),
    path('habits/add/', views.add_habit, name='add_habit'),
    path('habits/toggle/<int:habit_id>/', views.toggle_habit, name='toggle_habit'),
    path('habits/delete/<int:habit_id>/', views.delete_habit, name='delete_habit'),
]
