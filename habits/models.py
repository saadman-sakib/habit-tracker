from datetime import timedelta

from django.conf import settings
from django.db import models
from django.utils import timezone


class Habit(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='habits')
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def current_streak(self):
        today = timezone.localdate()
        has_today = self.logs.filter(date=today).exists()
        current_date = today if has_today else today - timedelta(days=1)
        streak = 0
        while self.logs.filter(date=current_date).exists():
            streak += 1
            current_date -= timedelta(days=1)
        return streak

    def is_completed_today(self):
        return self.logs.filter(date=timezone.localdate()).exists()


class HabitLog(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name='logs')
    date = models.DateField()

    class Meta:
        unique_together = ('habit', 'date')
        ordering = ['-date']

    def __str__(self):
        return f'{self.habit.name} on {self.date}'
