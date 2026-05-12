from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from expenses.models import Expense, Income
from django.db.models import Sum

@login_required
def dashboard_view(request):
    total_expense = Expense.objects.filter(
        user=request.user
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    total_income = Income.objects.filter(
        user=request.user
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    balance = total_income - total_expense

    # Expense by category
    category_data = (
        Expense.objects
        .filter(user=request.user)
        .values('category')
        .annotate(total=Sum('amount'))
    )

    categories = [item['category'] for item in category_data]
    category_totals = [float(item['total']) for item in category_data]

    return render(request, 'dashboard/dashboard.html', {
        'total_expense': float(total_expense),
        'total_income': float(total_income),
        'balance': float(balance),
        'categories': categories,
        'category_totals': category_totals,
    })