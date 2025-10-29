from .models import ChatGroup, GroupMessage
from channels.db import database_sync_to_async 
from django.contrib.auth.models import User
from datetime import datetime

@database_sync_to_async
def group_get_or_creat(group_name):
    """
    A helper method to create or get a group from database.
    """
    try:
        group = ChatGroup.objects.get_or_create(name=group_name)
        print("The group is", group)
        if not group:
            raise ChatGroup.DoesNotExist
        return group
    except Exception as e:
        print("Get group error", e)
        return e


@database_sync_to_async
def is_room_member(room_name, user):
    """Check if user is a member of the specified room"""
    try:
        room = ChatGroup.objects.get(name=room_name)
        return room.members.filter(id=user.id).exists()
    except ChatGroup.DoesNotExist:
        return False

@database_sync_to_async
def save_message(room_name, user, message_content):
    """Save message to the database"""
    try:
        room = ChatGroup.objects.get(name=room_name)
        GroupMessage.objects.create(
            room=room,
            user=user,
            content=message_content
        )
    except ChatGroup.DoesNotExist:
        pass

def get_current_timestamp():
    """Get current timestamp in formatted string"""
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')