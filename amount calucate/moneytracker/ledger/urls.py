from django.urls import path
from .views import dashboard, filter_records, add_person, add_transaction, edit_person, delete_person, edit_transaction, delete_transaction

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('filter/<str:period>/', filter_records, name='filter'),
    path('add-person/', add_person, name='add_person'),
    path('add-transaction/', add_transaction, name='add_transaction'),
    path('edit-person/<int:person_id>/', edit_person, name='edit_person'),
    path('delete-person/<int:person_id>/', delete_person, name='delete_person'),
    path('edit-transaction/<int:transaction_id>/', edit_transaction, name='edit_transaction'),
    path('delete-transaction/<int:transaction_id>/', delete_transaction, name='delete_transaction'),
]

