from datetime import timedelta
from math import ceil

from django.contrib.auth.decorators import login_required
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import HabitForm
from .models import Habit, HabitLog


def index(request):
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'habits/index.html')


@login_required
def home(request):
    habits = request.user.habits.all().order_by('-created_at')
    return render(request, 'habits/home.html', {'habits': habits})


@login_required
def habits_page(request):
    form = HabitForm()
    habits = request.user.habits.all().order_by('name')
    return render(request, 'habits/habits.html', {'habits': habits, 'form': form})


@login_required
def add_habit(request):
    if request.method != 'POST':
        return HttpResponseBadRequest('Invalid request')
    form = HabitForm(request.POST)
    if form.is_valid():
        habit = form.save(commit=False)
        habit.user = request.user
        habit.save()
    return redirect('habits')


@login_required
def toggle_habit(request, habit_id):
    if request.method != 'POST':
        return HttpResponseBadRequest('Invalid request')
    habit = get_object_or_404(Habit, pk=habit_id, user=request.user)
    today = timezone.localdate()
    log = HabitLog.objects.filter(habit=habit, date=today).first()
    if log:
        log.delete()
    else:
        HabitLog.objects.create(habit=habit, date=today)
    return redirect('habits')


@login_required
def delete_habit(request, habit_id):
    if request.method != 'POST':
        return HttpResponseBadRequest('Invalid request')
    habit = get_object_or_404(Habit, pk=habit_id, user=request.user)
    habit.delete()
    return redirect('habits')


@login_required
def score(request):
    today = timezone.localdate()
    start = today - timedelta(days=29)
    days = [start + timedelta(days=i) for i in range(30)]
    logs = HabitLog.objects.filter(habit__user=request.user, date__range=(start, today))
    counts = {date: 0 for date in days}
    for log in logs:
        if log.date in counts:
            counts[log.date] += 1
    max_count = max(counts.values()) if counts else 0
    daily_counts = []
    chart_max = 0
    scale_values = []
    if max_count:
        target_ticks = min(6, max_count + 1)
        scale_step = max(1, ceil(max_count / max(1, target_ticks - 1)))
        chart_max = ceil(max_count / scale_step) * scale_step
        scale_values = list(range(chart_max, -1, -scale_step))
    for date, count in counts.items():
        percent = (count / chart_max * 100) if chart_max else 0
        label = date.strftime('%b %d').replace(' 0', ' ')
        daily_counts.append({
            'date': date,
            'count': count,
            'percent': percent,
            'label': label,
        })
    total_completed = sum(counts.values())
    average = round(total_completed / 30, 1)
    if not chart_max:
        scale_values = [0]
    completed_dates = {(log.habit_id, log.date) for log in logs}
    habits = request.user.habits.all().order_by('name')
    habit_grid = []
    for habit in habits:
        cells = []
        for date in days:
            completed = (habit.id, date) in completed_dates
            cells.append({
                'date': date,
                'label': date.strftime('%b %d').replace(' 0', ' '),
                'starts_month': date.day == 1 and date != start,
                'completed': completed,
            })
        habit_grid.append({
            'habit': habit,
            'cells': cells,
        })
    day_labels = [
        {
            'date': date,
            'label': date.strftime('%d'),
            'month_label': date.strftime('%b %Y') if i == 0 or date.day == 1 else '',
            'starts_month': date.day == 1 and date != start,
            'index': i,
            'full_label': date.strftime('%b %d').replace(' 0', ' '),
        }
        for i, date in enumerate(days)
    ]
    return render(request, 'habits/score.html', {
        'daily_counts': daily_counts,
        'day_labels': day_labels,
        'habit_grid': habit_grid,
        'max_count': max_count,
        'total_completed': total_completed,
        'average': average,
        'scale_values': scale_values,
        'start': start,
        'end': today,
    })
