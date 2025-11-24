from uuid import uuid4
from django.db import models

# Create your models here.
class Product (models.Model) :
    id = models.UUIDField(primary_key=True, default=uuid4(), unique=True, editable=False)
    name = models.CharField(max_length=50)
    desc = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
