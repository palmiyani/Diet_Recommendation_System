from django.db import models

class UserProfile(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    weight = models.FloatField()
    height = models.FloatField()
    activity_level = models.CharField(max_length=100)
    goal = models.CharField(max_length=100)
    dietary_preferences = models.CharField(max_length=255)

    def _str_(self):
        return self.name


class DietPlan(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)  # One-to-one relationship
    plan = models.TextField()  # Store the diet plan as a JSON string

    def _str_(self):
        return f"Diet Plan for {self.user.name}"