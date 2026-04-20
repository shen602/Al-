from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Song, Rating, Favorite, PlayHistory
from django.utils import timezone

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

class SongSerializer(serializers.ModelSerializer):
    avg_rating = serializers.FloatField(read_only=True, default=0.0)
    rating_count = serializers.IntegerField(read_only=True, default=0)
    is_favorited = serializers.SerializerMethodField()
    is_rated = serializers.SerializerMethodField()

    class Meta:
        model = Song
        fields = '__all__'

    def get_is_favorited(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Favorite.objects.filter(user=request.user, song=obj).exists()
        return False

    def get_is_rated(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Rating.objects.filter(user=request.user, song=obj).exists()
        return False

class RatingSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    song = serializers.PrimaryKeyRelatedField(queryset=Song.objects.all())

    class Meta:
        model = Rating
        fields = ['id', 'user', 'song', 'score', 'comment', 'created_at']

class RatingWithSongSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    song = SongSerializer()

    class Meta:
        model = Rating
        fields = ['id', 'user', 'song', 'score', 'comment', 'created_at']

class FavoriteSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    song = SongSerializer()

    class Meta:
        model = Favorite
        fields = '__all__'

class PlayHistorySerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    song = SongSerializer()

    class Meta:
        model = PlayHistory
        fields = '__all__'
