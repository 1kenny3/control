from django.urls import path
from . import views
from .constants import LIST_CREATE, RETRIEVE_UPDATE_DESTROY

urlpatterns = [
    # Посты
    path("posts/", views.PostViewSet.as_view(LIST_CREATE)),
    path("posts/<int:id>/", views.PostViewSet.as_view(RETRIEVE_UPDATE_DESTROY)),

    # Комментарии
    path("posts/<int:id>/comments/", views.CommentListCreateAPIView.as_view()),
    path("comments/<int:id>/", views.CommentDetailAPIView.as_view()),
]
