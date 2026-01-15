from django.shortcuts import render, redirect, get_object_or_404
from .models import Transaction, Budget
from .forms import TransactionForm, BudgetForm
from django.db.models import Sum
from django.contrib.auth.decorators import login_required

# 1. Homepage (Dashboard) with Budget Logic
@login_required(login_url='/admin/')
def home(request):
    transactions = Transaction.objects.filter(user=request.user).order_by('-date')
    
    # Calculate Total Expense
    total_expenses = transactions.aggregate(Sum('amount'))['amount__sum'] or 0
    
    # Get or Create a Budget for the user
    budget, created = Budget.objects.get_or_create(user=request.user)
    
    # Alert Logic
    is_over_budget = False
    if budget.limit_amount > 0 and total_expenses > budget.limit_amount:
        is_over_budget = True
    
    context = {
        'transactions': transactions,
        'total_expenses': total_expenses,
        'budget': budget,
        'is_over_budget': is_over_budget
    }
    return render(request, 'index.html', context)

# 2. Add Expense (This was missing!)
@login_required(login_url='/admin/')
def add_expense(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()
            return redirect('home')
    else:
        form = TransactionForm()
    return render(request, 'add_expense.html', {'form': form})

# 3. Edit Expense
@login_required(login_url='/admin/')
def edit_expense(request, id):
    transaction = get_object_or_404(Transaction, id=id, user=request.user)
    
    if request.method == 'POST':
        form = TransactionForm(request.POST, instance=transaction)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TransactionForm(instance=transaction)
        
    return render(request, 'edit_expense.html', {'form': form})

# 4. Delete Expense
@login_required(login_url='/admin/')
def delete_expense(request, id):
    transaction = get_object_or_404(Transaction, id=id, user=request.user)
    if request.method == 'POST':
        transaction.delete()
    return redirect('home')

# 5. Set Budget
@login_required(login_url='/admin/')
def set_budget(request):
    budget, created = Budget.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = BudgetForm(request.POST, instance=budget)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BudgetForm(instance=budget)
    
    return render(request, 'set_budget.html', {'form': form})