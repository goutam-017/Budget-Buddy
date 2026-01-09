from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth.decorators import login_required
# from django.db.models import Q
from django.db.models import Sum
from django.contrib import messages



# Create your views here.
@login_required(login_url='login_')
def home(request):
    user = request.user

    total_income = Income.objects.filter(user_id=user.id).aggregate(total=Sum('amount'))['total'] or 0

    total_expense = Expense.objects.filter(user_id=user.id).aggregate(total=Sum('amount'))['total'] or 0

    balance = total_income - total_expense

    total_budget = Budget.objects.filter(user_id=user.id).aggregate(
    total=Sum('amount'))['total'] or 0



    context = {
        'total_income': total_income,
        'total_expense': total_expense,
        'balance': balance,
        'total_budget': total_budget
    }
    return render(request,'home.html',context)


@login_required(login_url='login_')
def income(request):
    if request.method=='POST':
        amount=request.POST['amount']
        category=request.POST['category']
        frequency=request.POST['frequency']
        date=request.POST['date']
        Income.objects.create(
            amount=amount,
            category=category,
            frequency=frequency,
            date=date,
            user=request.user
        )
        return redirect('incomepage')
    return render(request,'income.html')


@login_required(login_url='login_')
def expense(request):
    if request.method=='POST':
        amount=request.POST['amount']
        category=request.POST['category']
        date=request.POST['date']
        desc=request.POST['description']
        Expense.objects.create(
            amount=amount,
            category=category,
            description=desc,
            date=date,
            user=request.user
        )
        return redirect('expensespage')
    return render(request,'expense.html')


@login_required(login_url='login_')
def budget(request):
    if request.method=='POST':
        amount=request.POST['amount']
        category=request.POST['category']
        month=request.POST['month']
        year=request.POST['year']
        Budget.objects.create(
            amount=amount,
            category=category,
            month=month,
            year=year,
            user=request.user
        )
        return redirect('budgetpage')
    return render(request,'budget.html')

@login_required(login_url='login_')
def budgetpage(request):
    data=Budget.objects.filter(user = request.user)
    return render(request,'budgetpage.html',{'budget':data})

@login_required(login_url='login_')
def incomepage(request):
    user = request.user
    data=Income.objects.filter(user = request.user)
    total_income = Income.objects.filter(user_id=user.id).aggregate(total=Sum('amount'))['total'] or 0

    context={
        'income':data,
        'total_income':total_income
    }
    return render(request,'incomepage.html',context)


@login_required(login_url='login_')
def expensespage(request):
    user = request.user
    data=Expense.objects.filter(user = request.user)
    total_expenses = Expense.objects.filter(user_id=user.id).aggregate(total=Sum('amount'))['total'] or 0
    context={
        'expenses':data,
        'total_expenses':total_expenses
    }
    return render(request,'expensespage.html',context)


@login_required(login_url='login_')
def e_f_budget(request,pk):
    data=Budget.objects.get(id=pk)
    if request.method=='POST':
        amount=request.POST['amount']
        category=request.POST['category']
        month=request.POST['month']
        year=request.POST['year']

        data.category=category
        data.amount=amount
        data.month=month
        data.year=year
        data.save()
        messages.success(request, "Budget updated successfully!")

        return redirect('budgetpage')
    return render(request,'e_f_budget.html',{'data':data})


@login_required(login_url='login_')
def e_f_income(request,pk):
    data=Income.objects.get(id=pk)
    if request.method=='POST':
        amount=request.POST['amount']
        category=request.POST['category']
        frequency=request.POST['frequency']
        date=request.POST['date']

        data.category=category
        data.amount=amount
        data.frequency=frequency
        data.date=date
        data.save()

        messages.success(request, "Income updated successfully!")
        
        return redirect('incomepage')
    return render(request,'e_f_income.html',{'data':data})


@login_required(login_url='login_')
def e_f_expenses(request,pk):
    data=Expense.objects.get(id=pk)
    if request.method=='POST':
        amount=request.POST['amount']
        category=request.POST['category']
        date=request.POST['date']
        desc=request.POST['description']

        data.category=category
        data.amount=amount
        data.description=desc
        data.date=date
        data.save()

        messages.success(request, "Expenses updated successfully!")
        
        return redirect('expensespage')
    return render(request,'e_f_expenses.html',{'data':data})

