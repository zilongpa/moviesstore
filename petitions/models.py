from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Petition(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()

    @property
    def vote_count(self):
        return self.votes.count()

    @property
    def voted_users(self):
        return [vote.user for vote in self.votes.all()]


class Vote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    petition = models.ForeignKey(
        Petition, on_delete=models.CASCADE, related_name="votes")

    class Mete:
        unique_together = ("user", "petition")
