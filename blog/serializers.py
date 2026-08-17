from rest_framework import serializers
from .models import Post, Comment


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.username")

    class Meta:
        model = Comment
        fields = "id post author body created_at updated_at is_approved".split()
        read_only_fields = "id post author created_at updated_at".split()


class CommentValidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = "body".split()


class PostListSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.username")

    class Meta:
        model = Post
        fields = "id author title body created_at updated_at is_published".split()


class PostDetailSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.username")
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = "id author title body created_at updated_at is_published comments".split()


class PostValidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = "title body is_published".split()
