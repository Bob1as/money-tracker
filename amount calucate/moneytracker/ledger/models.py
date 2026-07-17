from django.db import models


class Person(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Transaction(models.Model):
    TRANSACTION_TYPE_CHOICES = [
        ('GIVEN', 'Given'),
        ('TAKEN', 'Taken'),
    ]

    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPE_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, default='')
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.person.name} - {self.transaction_type} - ₹{self.amount}"
