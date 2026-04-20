from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
from django.utils import timezone
from django.db.models import Avg, Count
from .models import Song, Rating, Favorite, PlayHistory
from .serializers import UserSerializer, SongSerializer, RatingSerializer, RatingWithSongSerializer, FavoriteSerializer, PlayHistorySerializer
from .recommend import get_recommendations, get_personalized_songs, get_similar_songs

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

    @action(detail=False, methods=['post'])
    def register(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token, created = Token.objects.get_or_create(user=user)
            return Response({'token': token.key, 'username': user.username}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def login(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        print(f'Login attempt: username={username}, password={password}')
        user = User.objects.filter(username=username).first()
        print(f'User found: {user}')
        if user and user.check_password(password):
            token, created = Token.objects.get_or_create(user=user)
            print(f'Login successful: token={token.key}')
            return Response({'token': token.key, 'username': user.username})
        print('Login failed: invalid credentials')
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

class SongViewSet(viewsets.ModelViewSet):
    queryset = Song.objects.all()
    serializer_class = SongSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = super().get_queryset()
        genre = self.request.query_params.get('genre')
        search = self.request.query_params.get('search')

        if genre:
            queryset = queryset.filter(genre=genre)
        if search:
            queryset = queryset.filter(title__icontains=search) | queryset.filter(artist__icontains=search)

        return queryset.order_by('-created_at')

    @action(detail=False, methods=['get'])
    def popular(self, request):
        limit = int(request.query_params.get('limit', 10))
        songs = Song.objects.order_by('-avg_rating', '-rating_count')[:limit]
        serializer = SongSerializer(songs, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def search(self, request):
        query = request.query_params.get('q', '')
        if not query:
            return Response({'error': 'Search query required'}, status=status.HTTP_400_BAD_REQUEST)

        songs = Song.objects.filter(
            title__icontains=query
        ) | Song.objects.filter(
            artist__icontains=query
        ) | Song.objects.filter(
            genre__icontains=query
        )

        serializer = SongSerializer(songs, many=True)
        return Response(serializer.data)

class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = super().get_queryset()
        song_id = self.request.query_params.get('song_id')
        if song_id:
            queryset = queryset.filter(song_id=song_id)
        return queryset

    def perform_create(self, serializer):
        rating = serializer.save(user=self.request.user)
        # 更新歌曲的平均评分
        song = rating.song
        ratings = Rating.objects.filter(song=song)
        if ratings:
            avg_rating = sum(r.score for r in ratings) / len(ratings)
            song.avg_rating = avg_rating
            song.rating_count = len(ratings)
        else:
            song.avg_rating = 0.0
            song.rating_count = 0
        song.save()

    def perform_update(self, serializer):
        rating = serializer.save()
        # 更新歌曲的平均评分
        song = rating.song
        ratings = Rating.objects.filter(song=song)
        if ratings:
            avg_rating = sum(r.score for r in ratings) / len(ratings)
            song.avg_rating = avg_rating
            song.rating_count = len(ratings)
        else:
            song.avg_rating = 0.0
            song.rating_count = 0
        song.save()

    @action(detail=False, methods=['get'])
    def my_ratings(self, request):
        ratings = Rating.objects.filter(user=request.user).select_related('song').order_by('-created_at')
        # 不使用分页，返回所有评分记录
        serializer = RatingWithSongSerializer(ratings, many=True)
        return Response(serializer.data)

class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def my_favorites(self, request):
        favorites = Favorite.objects.filter(user=request.user)
        serializer = SongSerializer([f.song for f in favorites], many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def toggle(self, request, pk=None):
        song_id = pk
        try:
            favorite = Favorite.objects.get(user=request.user, song_id=song_id)
            favorite.delete()
            return Response({'message': '已取消收藏'}, status=status.HTTP_200_OK)
        except Favorite.DoesNotExist:
            Favorite.objects.create(user=request.user, song_id=song_id)
            return Response({'message': '已添加到收藏'}, status=status.HTTP_201_CREATED)

class PlayHistoryViewSet(viewsets.ModelViewSet):
    queryset = PlayHistory.objects.all()
    serializer_class = PlayHistorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.filter(user=self.request.user).order_by('-last_played')

    def perform_create(self, serializer):
        # 检查是否已存在，存在则更新播放次数和时间
        try:
            play_history = PlayHistory.objects.get(user=self.request.user, song=self.request.data['song'])
            play_history.play_count += 1
            play_history.last_played = timezone.now()
            play_history.save()
        except PlayHistory.DoesNotExist:
            serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def recent(self, request):
        # 获取最近播放的10首歌曲
        play_histories = PlayHistory.objects.filter(
            user=request.user
        ).order_by('-last_played')[:10]
        serializer = SongSerializer([h.song for h in play_histories], many=True)
        return Response(serializer.data)

class RecommendationViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    def list(self, request):
        user = request.user
        recommendations = get_recommendations(user)
        serializer = SongSerializer(recommendations, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def personalized(self, request):
        """获取个性化推荐"""
        user = request.user
        n = int(request.query_params.get('n', 10))
        recommendations = get_personalized_songs(user, n)
        serializer = SongSerializer(recommendations, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def similar(self, request):
        """获取相似歌曲推荐"""
        song_id = request.query_params.get('song_id')
        if not song_id:
            return Response({'error': 'song_id is required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            song = Song.objects.get(id=song_id)
        except Song.DoesNotExist:
            return Response({'error': 'Song not found'}, status=status.HTTP_404_NOT_FOUND)

        n = int(request.query_params.get('n', 5))
        similar_songs = get_similar_songs(song, n)
        serializer = SongSerializer(similar_songs, many=True)
        return Response(serializer.data)
