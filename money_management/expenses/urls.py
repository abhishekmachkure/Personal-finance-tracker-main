from django.urls import path
from . import views

urlpatterns = [
    # Expenses
    path('', views.expense_list, name='expense_list'),
    path('add/', views.add_expense, name='add_expense'),
    path('delete/<int:id>/', views.delete_expense, name='delete_expense'),

    # Income
    path('income/', views.income_list, name='income_list'),
    path('income/add/', views.add_income, name='add_income'),
    path('income/delete/<int:id>/', views.delete_income, name='delete_income'),
]