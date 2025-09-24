from django.db import models
from django.utils import timezone
from enum import Enum


class User(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    

class Budget(models.Model):
    name = models.CharField(max_length=255)
    estimated_revenue = models.FloatField()
    alert_overbudget = models.BooleanField(default=False)
    alert_over_amount = models.BooleanField(default=False)
    alert_amount = models.FloatField(null=True, blank=True)
    overbudget = models.BooleanField(default=False)

    # Relationships
    users = models.ManyToManyField(User, through="BudgetUser", related_name="budgets")
    categories = models.ManyToManyField(Category, through="BudgetCategory", related_name="budgets")

    def __str__(self):
        return self.name


class BudgetUser(models.Model):
    budget = models.ForeignKey(Budget, on_delete=models.CASCADE, related_name="budget_users")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_budgets")
    estimate = models.FloatField()

    class Meta:
        unique_together = ("budget", "user")


class BudgetCategory(models.Model):
    budget = models.ForeignKey(Budget, on_delete=models.CASCADE, related_name="budget_categories")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="category_budgets")
    estimate = models.FloatField()


class TransactionType(models.TextChoices):
    REVENUE = "Revenue", "Revenue"
    EXPENSE = "Expense", "Expense"


class Transaction(models.Model):
    date = models.DateTimeField(default=timezone.now)
    user = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="transactions",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="transactions",
    )
    budget = models.ForeignKey(
        Budget,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="transactions",
    )
    type = models.CharField(max_length=20, choices=TransactionType.choices)
    amount = models.FloatField()
    description = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.type} - {self.amount} on {self.date.date()}"