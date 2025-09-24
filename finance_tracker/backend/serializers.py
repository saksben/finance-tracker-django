from rest_framework import serializers
from .models import User, Category, Budget, BudgetCategory, BudgetUser, Transaction, TransactionType


class CreateTransactionSerializer(serializers.ModelSerializer):
    userId = serializers.PrimaryKeyRelatedField(
        source="user", queryset=User.objects.all(), allow_null=True, required=False
    )
    categoryId = serializers.PrimaryKeyRelatedField(
        source="category", queryset=Category.objects.all()
    )
    budgetId = serializers.PrimaryKeyRelatedField(
        source="budget", queryset=Budget.objects.all(), allow_null=True, required=False
    )
    type = serializers.ChoiceField(choices=TransactionType.choices)

    class Meta:
        model = Transaction
        fields = [
            "id",
            "date",
            "userId",
            "categoryId",
            "budgetId",
            "type",
            "amount",
            "description",
        ]
        extra_kwargs = {"id": {"read_only": True}}


class UpdateTransactionSerializer(CreateTransactionSerializer):
    pass


class TransactionSerializer(serializers.ModelSerializer):
    userId = serializers.PrimaryKeyRelatedField(source="user", read_only=True)
    categoryId = serializers.PrimaryKeyRelatedField(source="category", read_only=True)
    budgetId = serializers.PrimaryKeyRelatedField(source="budget", read_only=True)

    class Meta:
        model = Transaction
        fields = [
            "id",
            "date",
            "userId",
            "categoryId",
            "budgetId",
            "type",
            "amount",
            "description",
        ]


class CreateUserSerializer(serializers.ModelSerializer):
    name = serializers.CharField()

    class Meta:
        model = User
        fields = ["id", "name"]
        extra_kwargs = {"id": {"read_only": True}}


class UpdateUserSerializer(serializers.ModelSerializer):
    name = serializers.CharField(required=False)

    class Meta:
        model = User
        fields = ["id", "name"]
        extra_kwargs = {"id": {"read_only": True}}


class UserSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField()
    transactions = TransactionSerializer(many=True, read_only=True)

    class Meta:
        model = User
        fields = ["id", "name", "transactions"]


class CreateCategorySerializer(serializers.ModelSerializer):
    name = serializers.CharField()

    class Meta:
        model = Category
        fields = ["id", "name"]
        extra_kwargs = {"id": {"read_only": True}}


class CategorySerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField()
    transactions = TransactionSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ["id", "name", "transactions"]


class BudgetUserInputSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    estimate = serializers.FloatField()


class BudgetCategoryInputSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    estimate = serializers.FloatField()


class CreateBudgetSerializer(serializers.ModelSerializer):
    users = BudgetUserInputSerializer(many=True)
    categories = BudgetCategoryInputSerializer(many=True)
    estimatedRevenue = serializers.FloatField(source="estimated_revenue")
    alertOverbudget = serializers.BooleanField(source="alert_overbudget")
    alertOverAmount = serializers.BooleanField(source="alert_over_amount")
    alertAmount = serializers.FloatField(source="alert_amount")
    overbudget = serializers.BooleanField(source="overbudget")

    class Meta:
        model = Budget
        fields = [
            "id",
            "name",
            "estimatedRevenue",
            "users",
            "categories",
            "alertOverbudget",
            "alertOverAmount",
            "alertAmount",
            "overbudget",
        ]

    def create(self, validated_data):
        users_data = validated_data.pop("users", [])
        categories_data = validated_data.pop("categories", [])
        budget = Budget.objects.create(**validated_data)

        for u in users_data:
            BudgetUser.objects.create(budget=budget, user_id=u["id"], estimate=u["estimate"])
        for c in categories_data:
            BudgetCategory.objects.create(budget=budget, category_id=c["id"], estimate=c["estimate"])

        return budget


class UpdateBudgetSerializer(CreateBudgetSerializer):
    def update(self, instance, validated_data):
        users_data = validated_data.pop("users", None)
        categories_data = validated_data.pop("categories", None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if users_data is not None:
            instance.users.all().delete()
            for u in users_data:
                BudgetUser.objects.create(budget=instance, user_id=u["id"], estimate=u["estimate"])

        if categories_data is not None:
            instance.categories.all().delete()
            for c in categories_data:
                BudgetCategory.objects.create(budget=instance, category_id=c["id"], estimate=c["estimate"])

        instance.save()
        return instance


class BudgetUserSerializer(serializers.ModelSerializer):
    userId = serializers.PrimaryKeyRelatedField(source="user", queryset=User.objects.all())
    estimate = serializers.FloatField()

    class Meta:
        model = BudgetUser
        fields = ["id", "userId", "estimate"]


class BudgetCategorySerializer(serializers.ModelSerializer):
    categoryId = serializers.PrimaryKeyRelatedField(source="category", read_only=True)
    estimate = serializers.FloatField()

    class Meta:
        model = BudgetCategory
        fields = ["id", "categoryId", "estimate"]


class BudgetSerializer(serializers.ModelSerializer):
    users = BudgetUserSerializer(source="budget_users", many=True, read_only=True)
    categories = BudgetCategorySerializer(source="budget_categories", many=True, read_only=True)
    transactions = TransactionSerializer(many=True, read_only=True)
    estimatedRevenue = serializers.FloatField(source="estimated_revenue")
    alertOverbudget = serializers.BooleanField(source="alert_overbudget")
    alertOverAmount = serializers.BooleanField(source="alert_over_amount")
    alertAmount = serializers.FloatField(source="alert_amount")
    overbudget = serializers.BooleanField(source="overbudget")

    class Meta:
        model = Budget
        fields = [
            "id",
            "name",
            "estimatedRevenue",
            "users",
            "categories",
            "transactions",
            "alertOverbudget",
            "alertOverAmount",
            "alertAmount",
            "overbudget",
        ]