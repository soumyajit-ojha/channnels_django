from django.urls import path
from .views import(
    ChatRoomListCreateView,
    ChatRoomDetailView,
    AddMemberAPIView,
    DiscardMemberAPIView,
    MessageListView,
) 

urlpatterns = [
path('rooms/', ChatRoomListCreateView.as_view()),
path('rooms/<int:pk>/', ChatRoomDetailView.as_view()),
path('rooms/<int:room_id>/join/', AddMemberAPIView.as_view()),
path('rooms/<int:room_id>/leave/', DiscardMemberAPIView.as_view()),
path('rooms/<int:room_id>/messages/', MessageListView.as_view()),
]