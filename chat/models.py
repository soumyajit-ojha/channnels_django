# chat/models.py
from django.db import models
from django.contrib.auth.models import User

class ChatGroup(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    admin = models.ManyToManyField(User, related_name='group_admins', blank=True)
    members = models.ManyToManyField(User, related_name='chat_groups', blank=True)
    
    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name
    def is_admin(self, user):
        return user in self.admin.all()
    
    def add_admin(self, user):
        """
        add a new admin
        """
        if user not in self.admin.all():
            self.admin.add(user)

    def remove_admin(self, user):
        """
        remove a admin from group.
        """
        if user in self.admin.all():
            self.admin.remove(user)

    def add_members(self, user):
        """
        add a user to group.
        """
        if user not in self.members.all():
            self.members.add(user)
    
    def remove_members(self, user):
        """
        remove a user from group.
        """
        if user in self.members.all():
            self.members.remove(user)
    
    

class GroupMessage(models.Model):
    room = models.ForeignKey(ChatGroup, on_delete=models.CASCADE, related_name='messages')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.user.username}: {self.content[:50]}'
    
    class Meta:
        ordering = ['timestamp']