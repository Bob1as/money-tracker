from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta
from .models import Person, Transaction
from .forms import PersonForm, TransactionForm


def dashboard(request):
    # All persons with their balances
    persons = Person.objects.all()
    
    # Calculate balance for each person
    for person in persons:
        total_given = Transaction.objects.filter(
            person=person, transaction_type='GIVEN'
        ).aggregate(Sum('amount'))['amount__sum'] or 0
        
        total_taken = Transaction.objects.filter(
            person=person, transaction_type='TAKEN'
        ).aggregate(Sum('amount'))['amount__sum'] or 0
        
        person.total_given = total_given
        person.total_taken = total_taken
        person.balance = total_given - total_taken

    # Totals
    total_given = Transaction.objects.filter(
        transaction_type='GIVEN'
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    total_taken = Transaction.objects.filter(
        transaction_type='TAKEN'
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    balance = total_given - total_taken

    context = {
        'persons': persons,
        'total_given': total_given,
        'total_taken': total_taken,
        'balance': balance
    }

    return render(request, 'dashboard.html', context)


def filter_records(request, period):
    today = timezone.now()

    if period == '7days':
        start_date = today - timedelta(days=7)
    elif period == '1month':
        start_date = today - timedelta(days=30)
    elif period == '1year':
        start_date = today - timedelta(days=365)
    else:
        start_date = None

    transactions = Transaction.objects.all()

    if start_date:
        transactions = transactions.filter(date__gte=start_date)

    total_given = transactions.filter(
        transaction_type='GIVEN'
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    total_taken = transactions.filter(
        transaction_type='TAKEN'
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    balance = total_given - total_taken

    context = {
        'transactions': transactions,
        'total_given': total_given,
        'total_taken': total_taken,
        'balance': balance,
        'period': period
    }

    return render(request, 'filtered.html', context)


def add_person(request):
    if request.method == 'POST':
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = PersonForm()
    return render(request, 'add_person.html', {'form': form})


def add_transaction(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = TransactionForm()
    return render(request, 'add_transaction.html', {'form': form})


def edit_person(request, person_id):
    person = get_object_or_404(Person, id=person_id)

    if request.method == 'POST':
        form = PersonForm(request.POST, instance=person)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = PersonForm(instance=person)

    return render(request, 'edit_person.html', {'form': form})


def delete_person(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    person.delete()
    return redirect('/')


def edit_transaction(request, transaction_id):
    transaction = get_object_or_404(Transaction, id=transaction_id)

    if request.method == 'POST':
        form = TransactionForm(request.POST, instance=transaction)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = TransactionForm(instance=transaction)

    return render(request, 'edit_transaction.html', {'form': form})


def delete_transaction(request, transaction_id):
    transaction = get_object_or_404(Transaction, id=transaction_id)
    transaction.delete()
    return redirect('/')

