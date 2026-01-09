from django.urls import path
from .views import *

urlpatterns=[
    path('', home,name='home'),
    path('income/', income, name='income'),
    path('expense/', expense,name='expense'),
    path('budget/', budget,name='budget'),
    path('budgetpage/', budgetpage,name='budgetpage'),
    path('expensespage/', expensespage,name='expensespage'),
    path('incomepage/', incomepage,name='incomepage'),
    path('e_f_income/<int:pk>', e_f_income,name='e_f_income'),
    path('e_f_expenses/<int:pk>', e_f_expenses,name='e_f_expenses'),
    path('e_f_budget/<int:pk>', e_f_budget,name='e_f_budget'),

]