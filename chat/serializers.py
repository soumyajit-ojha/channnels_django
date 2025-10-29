# chat/serializers.py
from rest_framework import serializers
from .models import ChatGroup, GroupMessage
from users.serializers import UserSerializer

class MessageSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = GroupMessage
        fields = ['id', 'user', 'content', 'timestamp']

class ChatRoomSerializer(serializers.ModelSerializer):
    created_by = UserSerializer(read_only=True)
    members = UserSerializer(many=True, read_only=True)
    message_count = serializers.SerializerMethodField()
    
    class Meta:
        model = ChatGroup
        fields = ['id', 'name', 'description', 'created_at', 'created_by', 'members', 'message_count']
    
    def get_message_count(self, obj):
        return obj.messages.count()

class ChatRoomCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatGroup
        fields = ['name', 'description']