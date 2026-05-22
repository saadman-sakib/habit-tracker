from django.contrib import admin
from django.urls import include, path
from habits import views as habit_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', habit_views.index, name='index'),
    path('', include('habits.urls')),
    path('accounts/', include('allauth.urls')),
]