from django.shortcuts import get_object_or_404
from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from .models import Comment, Post
from .permissions import IsAuthorOrReadOnly
from .serializers import (
    CommentSerializer,
    CommentValidateSerializer,
    PostDetailSerializer,
    PostListSerializer,
    PostValidateSerializer,
)


class CustomPagination(PageNumberPagination):
    page_size = 3


class PostViewSet(ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostDetailSerializer
    pagination_class = CustomPagination
    lookup_field = "id"

    def get_permissions(self):
        if self.action in ["update", "partial_update", "destroy"]:
            return [IsAuthorOrReadOnly()]
        elif self.action == "create":
            return [IsAuthenticated()]
        return []

    def get_serializer_class(self):
        if self.action == "list":
            return PostListSerializer
        elif self.action in ["create", "update", "partial_update"]:
            return PostValidateSerializer
        return PostDetailSerializer

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CommentListCreateAPIView(ListCreateAPIView):
    serializer_class = CommentSerializer
    pagination_class = CustomPagination

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated()]
        return []

    def get_serializer_class(self):
        if self.request.method == "POST":
            return CommentValidateSerializer
        return CommentSerializer

    def get_queryset(self):
        post_id = self.kwargs.get("id")
        return Comment.objects.filter(post_id=post_id)

    def perform_create(self, serializer):
        post = get_object_or_404(Post, id=self.kwargs.get("id"))
        serializer.save(author=self.request.user, post=post)


class CommentDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    lookup_field = "id"
    permission_classes = [IsAuthorOrReadOnly]
