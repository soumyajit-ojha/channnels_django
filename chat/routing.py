from django.urls import re_path
from .consumers import(
    # MyWebsocketConsumer,
    ChatConsumer,
)

websocket_urlpatterns = [
    # path("ws/wsc/", MyWebsocketConsumer.as_asgi()),
    re_path(r'ws/chat/(?P<room_name>\w+)/$', ChatConsumer.as_asgi()),
    # re_path(r'^ws/chat/(?P<room_name>\w+)/$', ChatConsumer.as_asgi()),
]