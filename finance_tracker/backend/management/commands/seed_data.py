from django.core.management.base import BaseCommand
from django.utils import timezone
from finance_tracker.backend.models import User, Category, Transaction, TransactionType, Budget, BudgetUser, BudgetCategory
from datetime import datetime, timezone

class Command(BaseCommand):
    help = "Seed initial database data if tables are empty"

    def handle(self, *args, **options):
        self.seed_users()
        self.seed_categories()
        self.seed_transactions()
        self.seed_budgets()
        self.stdout.write(self.style.SUCCESS("Database seeding complete!"))

    def seed_users(self):
        if User.objects.count() == 0:
            users = [
                User(name="Me"),
                User(name="Dad"),
                User(name="Mom"),
                User(name="Jonathan")
            ]
            User.objects.bulk_create(users)
            self.stdout.write(self.style.SUCCESS("Seeded Users!"))

    def seed_categories(self):
        if Category.objects.count() == 0:
            categories = [
                Category(name="Food"),
                Category(name="Rent"),
                Category(name="Budget")
            ]
            Category.objects.bulk_create(categories)
            self.stdout.write(self.style.SUCCESS("Seeded Categories!"))

    def seed_transactions(self):
        if Transaction.objects.count() == 0:
            # Fetch necessary Users and Categories
            users = {u.name: u for u in User.objects.all()}
            categories = {c.name: c for c in Category.objects.all()}

            transactions = [
                Transaction(
                    date=datetime(2024, 6, 4, 0, 0, tzinfo=timezone.utc),
                    user=users.get("Me"),
                    type=TransactionType.REVENUE,
                    amount=1065.0,
                    description="pymt",
                    category=categories.get("Budget")
                ),
                Transaction(
                    date=datetime(2024, 6, 5, 0, 0, tzinfo=timezone.utc),
                    user=users.get("Jonathan"),
                    type=TransactionType.REVENUE,
                    amount=1204.0,
                    description="pymt",
                    category=categories.get("Budget")
                ),
                Transaction(
                    date=datetime(2024, 6, 8, 0, 0, tzinfo=timezone.utc),
                    user=users.get("Dad"),
                    type=TransactionType.REVENUE,
                    amount=2.0,
                    description="pymt",
                    category=categories.get("Budget")
                ),
                Transaction(
                    date=datetime(2024, 6, 11, 0, 0, tzinfo=timezone.utc),
                    type=TransactionType.EXPENSE,
                    amount=3942.0,
                    description="expenses",
                    category=categories.get("Budget")
                ),
                Transaction(
                    date=datetime(2024, 6, 15, 0, 0, tzinfo=timezone.utc),
                    type=TransactionType.EXPENSE,
                    amount=3000.0,
                    description="rent",
                    category=categories.get("Rent")
                ),
                Transaction(
                    date=datetime(2024, 6, 16, 0, 0, tzinfo=timezone.utc),
                    type=TransactionType.EXPENSE,
                    amount=50.0,
                    description="Pizza",
                    category=categories.get("Food")
                ),
                Transaction(
                    date=datetime(2024, 6, 17, 0, 0, tzinfo=timezone.utc),
                    user=users.get("Me"),
                    type=TransactionType.REVENUE,
                    amount=1500.0,
                    description="pymt",
                    category=categories.get("Rent")
                ),
            ]

            Transaction.objects.bulk_create(transactions)
            self.stdout.write(self.style.SUCCESS("Seeded Transactions!"))

    def seed_budgets(self):
        if Budget.objects.count() == 0:
            users = {u.name: u for u in User.objects.all()}
            categories = {c.name: c for c in Category.objects.all()}

            # Personal Account
            personal = Budget.objects.create(
                name="Personal Account",
                estimated_revenue=2000.0,
                alert_overbudget=True,
                alert_over_amount=True,
                alert_amount=1000.0,
                overbudget=False
            )

            BudgetUser.objects.create(
                budget=personal,
                user=users.get("Me"),
                estimate=1550.0
            )

            BudgetCategory.objects.bulk_create([
                BudgetCategory(budget=personal, category=categories.get("Food"), estimate=50.0),
                BudgetCategory(budget=personal, category=categories.get("Rent"), estimate=1500.0)
            ])

            # Joint Account
            joint = Budget.objects.create(
                name="Joint Account",
                estimated_revenue=3870.0,
                alert_overbudget=False,
                alert_over_amount=False,
                overbudget=False
            )

            BudgetUser.objects.bulk_create([
                BudgetUser(budget=joint, user=users.get("Me"), estimate=1333.0),
                BudgetUser(budget=joint, user=users.get("Jonathan"), estimate=1204.0),
                BudgetUser(budget=joint, user=users.get("Dad"), estimate=1333.0)
            ])

            BudgetCategory.objects.create(
                budget=joint, category=categories.get("Budget"), estimate=3870.0
            )

            self.stdout.write(self.style.SUCCESS("Seeded Budgets!"))
