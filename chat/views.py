from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from .models import ChatGroup, GroupMessage
from .serializers import (
    ChatRoomSerializer, 
    ChatRoomCreateSerializer, 
    MessageSerializer
)

class ChatRoomListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        rooms = ChatGroup.objects.filter(members=request.user)
        serializer = ChatRoomSerializer(rooms, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ChatRoomCreateSerializer(data=request.data)
        if serializer.is_valid():
            room = serializer.save(created_by=request.user)
            room.members.add(request.user)  # add as a member
            room.admin.add(request.user)    # add as a admin
            return Response(ChatRoomSerializer(room).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ChatRoomDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, pk):
        try:
            return ChatGroup.objects.get(pk=pk, members=self.request.user)
        except ChatGroup.DoesNotExist:
            return None

    def get(self, request, pk):
        room = self.get_object(pk)
        if room is None:
            return Response({'error': 'Room not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = ChatRoomSerializer(room)
        return Response(serializer.data)

    def put(self, request, pk):
        room = self.get_object(pk)
        if room is None:
            return Response({'error': 'Room not found'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = ChatRoomSerializer(room, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        room = self.get_object(pk)
        if room is None:
            return Response({'error': 'Room not found'}, status=status.HTTP_404_NOT_FOUND)
        room.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class AddMemberAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, room_id):
        try:
            room = ChatGroup.objects.get(id=room_id)
            if not room:
                raise ChatGroup.DoesNotExist
            if not (request.user in room.admin.all()):
                return Response({"message":"You Don't have permission to do this."})
            user_id = request.get("userid")
            user = User.objects.get(pk=user_id)
            if not user:
                raise User.DoesNotExist
            room.members.add(user)
            return Response({'message': 'Successfully joined room'})
        except ChatGroup.DoesNotExist:
            return Response({'error': 'Room not found'}, status=status.HTTP_404_NOT_FOUND)

class DiscardMemberAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, room_id):
        try:
            room = ChatGroup.objects.get(id=room_id, members=request.user)
            room.members.remove(request.user)
            return Response({'message': 'Successfully left room'})
        except ChatGroup.DoesNotExist:
            return Response({'error': 'Room not found'}, status=status.HTTP_404_NOT_FOUND)

class MessageListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, room_id):
        if not ChatGroup.objects.filter(id=room_id, members=request.user).exists():
            return Response({'error': 'Room not found or access denied'}, status=status.HTTP_404_NOT_FOUND)
        
        messages = GroupMessage.objects.filter(room_id=room_id).order_by('-timestamp')[:50]
        serializer = MessageSerializer(messages, many=True)
        return Response(serializer.data)
    
