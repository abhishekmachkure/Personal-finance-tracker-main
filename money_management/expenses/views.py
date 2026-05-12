from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Expense

@login_required
def expense_list(request):
    expenses = Expense.objects.filter(user=request.user)

    # FILTERS
    category = request.GET.get('category')
    if category:
        expenses = expenses.filter(category=category)

    return render(request, 'expenses/expense_list.html', {
        'expenses': expenses
    })


@login_required
def add_expense(request):
    if request.method == 'POST':
        Expense.objects.create(
            user=request.user,
            title=request.POST['title'],
            amount=request.POST['amount'],
            category=request.POST['category'],
            date=request.POST['date'],
            notes=request.POST.get('notes', '')
        )
        return redirect('expense_list')

    return render(request, 'expenses/add_expense.html')


@login_required
def delete_expense(request, id):
    expense = Expense.objects.get(id=id, user=request.user)
    expense.delete()
    return redirect('expense_list')


from .models import Income

@login_required
def income_list(request):
    incomes = Income.objects.filter(user=request.user)

    source = request.GET.get('source')
    if source:
        incomes = incomes.filter(source=source)

    return render(request, 'expenses/income_list.html', {
        'incomes': incomes
    })


@login_required
def add_income(request):
    if request.method == 'POST':
        Income.objects.create(
            user=request.user,
            source=request.POST['source'],
            amount=request.POST['amount'],
            date=request.POST['date'],
            notes=request.POST.get('notes', '')
        )
        return redirect('income_list')

    return render(request, 'expenses/add_income.html')


@login_required
def delete_income(request, id):
    income = Income.objects.get(id=id, user=request.user)
    income.delete()
    return redirect('income_list')