from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, ExpenseForm
from .models import Expense
from django.db.models import Sum
from django.shortcuts import get_object_or_404

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Registration successful. Please login.")
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    expenses = Expense.objects.filter(user=request.user)
    total_expenses = expenses.count()
    total_spent = expenses.aggregate(
    Sum('amount')
    )['amount__sum'] or 0
    context = {'expenses': expenses,'total_expenses': total_expenses,'total_spent': total_spent,}
    return render(request, 'dashboard.html', context)

@login_required
def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('dashboard')
    else:
        form = ExpenseForm()
    return render(request, 'add_expense.html', {'form': form})

@login_required
def edit_expense(request, id):
    expense = get_object_or_404(Expense,id=id,user=request.user)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
        else:
          form = ExpenseForm(instance=expense)
    return render(request,'edit_expense.html',{'form': form})

@login_required
def delete_expense(request, id):
    expense = get_object_or_404(Expense,id=id,user=request.user)
    if request.method == 'POST':
        expense.delete()
        return redirect('dashboard')
    return render(request,'delete_expense.html',{'expense': expense})
