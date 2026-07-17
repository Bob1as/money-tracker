#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

# Add the project directory to the path - must be done before Django imports
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
# Add moneytracker directory so 'ledger' can be found as a module
MONEYTRACKER_DIR = os.path.join(PROJECT_DIR, 'moneytracker')
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)
if MONEYTRACKER_DIR not in sys.path:
    sys.path.insert(0, MONEYTRACKER_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moneytracker.settings')


def main():
    """Run administrative tasks."""
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()

