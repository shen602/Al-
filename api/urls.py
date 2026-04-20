from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, SongViewSet, RatingViewSet, FavoriteViewSet, PlayHistoryViewSet, RecommendationViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'songs', SongViewSet)
router.register(r'ratings', RatingViewSet)
router.register(r'favorites', FavoriteViewSet)
router.register(r'play-history', PlayHistoryViewSet)
router.register(r'recommendations', RecommendationViewSet, basename='recommendation')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', UserViewSet.as_view({'post': 'register'}), name='register'),
    path('login/', UserViewSet.as_view({'post': 'login'}), name='login'),
    path('my-ratings/', RatingViewSet.as_view({'get': 'my_ratings'}), name='my-ratings'),
]
