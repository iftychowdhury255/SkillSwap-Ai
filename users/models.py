# users/models.py
from django.db import models
from django.contrib.auth.models import User

# যদি extra field যোগ করতে চাও, তাহলে extend করতে পারো
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.user.username
