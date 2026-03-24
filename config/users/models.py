from django.db import models

class User(models.Model):
    telegram_id = models.BigIntegerField(unique=True)
    first_name = models.CharField(max_length=255)

    def __str__(self):
        return self.first_name