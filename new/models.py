from django.db import models

class StoredCredential(models.Model):
    username = models.CharField(max_length=150)
    password = models.CharField(max_length=128)  # Stores the hashed string

    def __str__(self):
        return self.username
