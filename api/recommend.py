import numpy as np
import pandas as pd
from .models import Song, Rating, Favorite
from django.db.models import Avg, Count

# 基于用户的协同过滤推荐算法
def get_recommendations(user, k=10, n=20):
    """
    获取推荐歌曲，采用混合推荐策略：
    1. 基于用户的协同过滤（如果用户评分足够多）
    2. 基于内容的推荐（根据用户评分过的歌曲类型推荐相似类型）
    3. 热门推荐（冷启动或评分不足时）
    """
    # 获取用户评分过的歌曲
    user_ratings = Rating.objects.filter(user=user)

    # 冷启动处理：如果用户评分不足5首，返回热门歌曲
    if len(user_ratings) < 5:
        return get_hot_songs(n)

    # 获取用户喜欢的类型
    liked_genres = set()
    for rating in user_ratings:
        song = rating.song
        liked_genres.add(song.genre)

    # 获取所有用户和歌曲
    all_users = set()
    all_songs = set()
    ratings = Rating.objects.all()

    for rating in ratings:
        all_users.add(rating.user.id)
        all_songs.add(rating.song.id)

    all_users = sorted(all_users)
    all_songs = sorted(all_songs)

    # 创建用户-歌曲评分矩阵
    user_song_matrix = pd.DataFrame(
        0,
        index=all_users,
        columns=all_songs
    )

    for rating in ratings:
        user_song_matrix.loc[rating.user.id, rating.song.id] = rating.score

    # 计算用户之间的相似度（余弦相似度）
    def cosine_similarity(v1, v2):
        dot_product = np.dot(v1, v2)
        norm_v1 = np.linalg.norm(v1)
        norm_v2 = np.linalg.norm(v2)
        if norm_v1 == 0 or norm_v2 == 0:
            return 0
        return dot_product / (norm_v1 * norm_v2)

    # 计算目标用户与其他用户的相似度
    target_user_id = user.id
    similarities = []

    for other_user_id in all_users:
        if other_user_id == target_user_id:
            continue
        similarity = cosine_similarity(
            user_song_matrix.loc[target_user_id].values,
            user_song_matrix.loc[other_user_id].values
        )
        similarities.append((other_user_id, similarity))

    # 按相似度排序，取前k个最相似的用户
    similarities.sort(key=lambda x: x[1], reverse=True)
    top_k_users = similarities[:k]

    # 计算推荐分数
    recommendations = {}
    target_user_ratings = set(r.song.id for r in user_ratings)

    for user_id, similarity in top_k_users:
        for song_id in all_songs:
            if song_id not in target_user_ratings:
                score = user_song_matrix.loc[user_id, song_id]
                if score > 0:
                    if song_id not in recommendations:
                        recommendations[song_id] = 0
                    recommendations[song_id] += score * similarity

    # 按推荐分数排序，取前n首歌曲
    sorted_recommendations = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)[:n]

    # 获取推荐歌曲对象
    recommended_song_ids = [song_id for song_id, _ in sorted_recommendations]
    recommended_songs = Song.objects.filter(id__in=recommended_song_ids)

    # 基于内容的推荐增强
    if len(recommended_songs) < n:
        # 获取用户最喜欢的类型
        favorite_genre = get_user_favorite_genre(user_ratings)
        if favorite_genre:
            # 添加该类型的歌曲
            genre_songs = Song.objects.filter(genre=favorite_genre).exclude(
                id__in=recommended_song_ids
            )[:n - len(recommended_songs)]
            recommended_songs = list(recommended_songs) + list(genre_songs)

    return recommended_songs[:n]

def get_hot_songs(n=20):
    """获取热门歌曲"""
    return Song.objects.order_by('-avg_rating', '-rating_count')[:n]

def get_user_favorite_genre(user_ratings):
    """获取用户最喜欢的音乐类型"""
    if not user_ratings.exists():
        return None

    genre_scores = {}
    for rating in user_ratings:
        song = rating.song
        genre_scores[song.genre] = genre_scores.get(song.genre, 0) + rating.score

    if not genre_scores:
        return None

    return max(genre_scores, key=genre_scores.get)

def get_personalized_songs(user, n=10):
    """
    获取个性化推荐歌曲，优先推荐用户喜欢类型的歌曲
    """
    user_ratings = Rating.objects.filter(user=user)

    if len(user_ratings) < 3:
        return get_hot_songs(n)

    # 获取用户最喜欢的类型
    favorite_genre = get_user_favorite_genre(user_ratings)

    if favorite_genre:
        # 推荐该类型的歌曲
        return Song.objects.filter(
            genre=favorite_genre
        ).order_by('-avg_rating', '-rating_count')[:n]
    else:
        return get_hot_songs(n)

def get_similar_songs(song, n=5):
    """
    根据歌曲推荐相似歌曲（基于类型和艺术家）
    """
    return Song.objects.filter(
        genre=song.genre
    ).exclude(
        id=song.id
    ).order_by('-avg_rating', '-rating_count')[:n]
