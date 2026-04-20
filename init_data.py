import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'music_recommendation_system.settings')
django.setup()

from django.contrib.auth.models import User
from api.models import Song, Rating

# 创建测试用户
def create_test_users():
    users = [
        {'username': 'user1', 'password': 'password123'},
        {'username': 'user2', 'password': 'password123'},
        {'username': 'user3', 'password': 'password123'},
    ]
    
    created_users = []
    for user_data in users:
        user, created = User.objects.get_or_create(username=user_data['username'])
        if created:
            user.set_password(user_data['password'])
            user.save()
        created_users.append(user)
    return created_users

# 创建歌曲数据
def create_songs():
    songs_data = [
        {
            'title': '孤勇者',
            'artist': '陈奕迅',
            'album': '孤勇者',
            'genre': '流行',
            'year': 2022,
            'duration': '4:16',
            'description': '电影《英雄联盟：双城之战》中文主题曲',
            'cover_url': 'https://p2.music.126.net/6y-UleORITEDbvrf_B8gJg==/109951167496319563.jpg'
        },
        {
            'title': '起风了',
            'artist': '买辣椒也用券',
            'album': '起风了',
            'genre': '流行',
            'year': 2018,
            'duration': '5:23',
            'description': '改编自日本歌曲《ヤキモチ》',
            'cover_url': 'https://p2.music.126.net/7iB2x9D2zFj4r0S7Q7X4aA==/109951163087170914.jpg'
        },
        {
            'title': '海阔天空',
            'artist': 'Beyond',
            'album': '乐与怒',
            'genre': '摇滚',
            'year': 1993,
            'duration': '5:26',
            'description': 'Beyond经典代表作',
            'cover_url': 'https://p2.music.126.net/6tZ5yQk2j1X6G0L0i7K7jQ==/109951163087170914.jpg'
        },
        {
            'title': '成都',
            'artist': '赵雷',
            'album': '无法长大',
            'genre': '民谣',
            'year': 2016,
            'duration': '5:28',
            'description': '赵雷代表作，描绘成都的生活',
            'cover_url': 'https://p2.music.126.net/6y-UleORITEDbvrf_B8gJg==/109951167496319563.jpg'
        },
        {
            'title': '电音之王',
            'artist': '王绎龙',
            'album': '电音之王',
            'genre': '电子',
            'year': 2011,
            'duration': '3:28',
            'description': '电子音乐代表作',
            'cover_url': 'https://p2.music.126.net/7iB2x9D2zFj4r0S7Q7X4aA==/109951163087170914.jpg'
        },
        {
            'title': '月光奏鸣曲',
            'artist': '贝多芬',
            'album': '贝多芬钢琴奏鸣曲',
            'genre': '古典',
            'year': 1801,
            'duration': '15:30',
            'description': '贝多芬经典钢琴曲',
            'cover_url': 'https://p2.music.126.net/6tZ5yQk2j1X6G0L0i7K7jQ==/109951163087170914.jpg'
        },
        {
            'title': 'Love Story',
            'artist': 'Taylor Swift',
            'album': 'Fearless',
            'genre': '流行',
            'year': 2008,
            'duration': '3:55',
            'description': 'Taylor Swift代表作',
            'cover_url': 'https://p2.music.126.net/6y-UleORITEDbvrf_B8gJg==/109951167496319563.jpg'
        },
        {
            'title': 'Shape of You',
            'artist': 'Ed Sheeran',
            'album': '÷ (Divide)',
            'genre': '流行',
            'year': 2017,
            'duration': '3:53',
            'description': 'Ed Sheeran热门单曲',
            'cover_url': 'https://p2.music.126.net/7iB2x9D2zFj4r0S7Q7X4aA==/109951163087170914.jpg'
        },
        {
            'title': 'Hotel California',
            'artist': 'Eagles',
            'album': 'Hotel California',
            'genre': '摇滚',
            'year': 1977,
            'duration': '6:30',
            'description': 'Eagles经典代表作',
            'cover_url': 'https://p2.music.126.net/6tZ5yQk2j1X6G0L0i7K7jQ==/109951163087170914.jpg'
        },
        {
            'title': 'Let It Be',
            'artist': 'The Beatles',
            'album': 'Let It Be',
            'genre': '摇滚',
            'year': 1970,
            'duration': '3:50',
            'description': 'The Beatles经典歌曲',
            'cover_url': 'https://p2.music.126.net/6y-UleORITEDbvrf_B8gJg==/109951167496319563.jpg'
        },
        {
            'title': 'Yesterday',
            'artist': 'The Beatles',
            'album': 'Help!',
            'genre': '摇滚',
            'year': 1965,
            'duration': '2:03',
            'description': 'The Beatles经典抒情歌曲',
            'cover_url': 'https://p2.music.126.net/7iB2x9D2zFj4r0S7Q7X4aA==/109951163087170914.jpg'
        },
        {
            'title': 'Imagine',
            'artist': 'John Lennon',
            'album': 'Imagine',
            'genre': '摇滚',
            'year': 1971,
            'duration': '3:04',
            'description': 'John Lennon代表作',
            'cover_url': 'https://p2.music.126.net/6tZ5yQk2j1X6G0L0i7K7jQ==/109951163087170914.jpg'
        },
        {
            'title': 'Perfect',
            'artist': 'Ed Sheeran',
            'album': '÷ (Divide)',
            'genre': '流行',
            'year': 2017,
            'duration': '4:23',
            'description': 'Ed Sheeran浪漫单曲',
            'cover_url': 'https://p2.music.126.net/6y-UleORITEDbvrf_B8gJg==/109951167496319563.jpg'
        },
        {
            'title': 'Blinding Lights',
            'artist': 'The Weeknd',
            'album': 'After Hours',
            'genre': '流行',
            'year': 2020,
            'duration': '3:20',
            'description': 'The Weeknd热门单曲',
            'cover_url': 'https://p2.music.126.net/7iB2x9D2zFj4r0S7Q7X4aA==/109951163087170914.jpg'
        },
        {
            'title': 'Unholy',
            'artist': 'Sam Smith & Kim Petras',
            'album': 'Unholy',
            'genre': '流行',
            'year': 2022,
            'duration': '2:37',
            'description': 'Sam Smith和Kim Petras合作单曲',
            'cover_url': 'https://p2.music.126.net/6tZ5yQk2j1X6G0L0i7K7jQ==/109951163087170914.jpg'
        },
        {
            'title': 'Watermelon Sugar',
            'artist': 'Harry Styles',
            'album': 'Fine Line',
            'genre': '流行',
            'year': 2019,
            'duration': '2:54',
            'description': 'Harry Styles夏日单曲',
            'cover_url': 'https://p2.music.126.net/6y-UleORITEDbvrf_B8gJg==/109951167496319563.jpg'
        },
        {
            'title': 'Levitating',
            'artist': 'Dua Lipa',
            'album': 'Future Nostalgia',
            'genre': '流行',
            'year': 2020,
            'duration': '3:23',
            'description': 'Dua Lipa复古迪斯科单曲',
            'cover_url': 'https://p2.music.126.net/7iB2x9D2zFj4r0S7Q7X4aA==/109951163087170914.jpg'
        },
        {
            'title': 'Save Your Tears',
            'artist': 'The Weeknd',
            'album': 'After Hours',
            'genre': '流行',
            'year': 2020,
            'duration': '3:35',
            'description': 'The Weeknd热门单曲',
            'cover_url': 'https://p2.music.126.net/6tZ5yQk2j1X6G0L0i7K7jQ==/109951163087170914.jpg'
        },
        {
            'title': 'Good 4 U',
            'artist': 'Olivia Rodrigo',
            'album': 'SOUR',
            'genre': '流行',
            'year': 2021,
            'duration': '2:58',
            'description': 'Olivia Rodrigo摇滚单曲',
            'cover_url': 'https://p2.music.126.net/6y-UleORITEDbvrf_B8gJg==/109951167496319563.jpg'
        },
        {
            'title': 'Shivers',
            'artist': 'Ed Sheeran',
            'album': '=',
            'genre': '流行',
            'year': 2021,
            'duration': '3:28',
            'description': 'Ed Sheeran热门单曲',
            'cover_url': 'https://p2.music.126.net/7iB2x9D2zFj4r0S7Q7X4aA==/109951163087170914.jpg'
        },
        {
            'title': 'Bad Habits',
            'artist': 'Ed Sheeran',
            'album': '=',
            'genre': '流行',
            'year': 2021,
            'duration': '3:58',
            'description': 'Ed Sheeran电子流行单曲',
            'cover_url': 'https://p2.music.126.net/6tZ5yQk2j1X6G0L0i7K7jQ==/109951163087170914.jpg'
        },
        {
            'title': 'Stay',
            'artist': 'The Kid LAROI & Justin Bieber',
            'album': 'F*CK LOVE 3+',
            'genre': '流行',
            'year': 2021,
            'duration': '2:21',
            'description': 'The Kid LAROI和Justin Bieber合作单曲',
            'cover_url': 'https://p2.music.126.net/6y-UleORITEDbvrf_B8gJg==/109951167496319563.jpg'
        },
        {
            'title': 'Peaches',
            'artist': 'Justin Bieber ft. Daniel Caesar & Giveon',
            'album': 'Justice',
            'genre': 'R&B',
            'year': 2021,
            'duration': '3:18',
            'description': 'Justin Bieber R&B单曲',
            'cover_url': 'https://p2.music.126.net/7iB2x9D2zFj4r0S7Q7X4aA==/109951163087170914.jpg'
        },
        {
            'title': 'Montero (Call Me By Your Name)',
            'artist': 'Lil Nas X',
            'album': 'Montero',
            'genre': '嘻哈',
            'year': 2021,
            'duration': '2:17',
            'description': 'Lil Nas X热门单曲',
            'cover_url': 'https://p2.music.126.net/6tZ5yQk2j1X6G0L0i7K7jQ==/109951163087170914.jpg'
        },
        {
            'title': 'Dynamite',
            'artist': 'BTS',
            'album': 'Dynamite',
            'genre': '流行',
            'year': 2020,
            'duration': '3:19',
            'description': 'BTS英文单曲',
            'cover_url': 'https://p2.music.126.net/6y-UleORITEDbvrf_B8gJg==/109951167496319563.jpg'
        },
        {
            'title': 'Butter',
            'artist': 'BTS',
            'album': 'Butter',
            'genre': '流行',
            'year': 2021,
            'duration': '2:44',
            'description': 'BTS英文单曲',
            'cover_url': 'https://p2.music.126.net/7iB2x9D2zFj4r0S7Q7X4aA==/109951163087170914.jpg'
        },
        {
            'title': 'Permission to Dance',
            'artist': 'BTS',
            'album': 'Permission to Dance',
            'genre': '流行',
            'year': 2021,
            'duration': '3:04',
            'description': 'BTS英文单曲',
            'cover_url': 'https://p2.music.126.net/6tZ5yQk2j1X6G0L0i7K7jQ==/109951163087170914.jpg'
        },
        {
            'title': 'Industry Baby',
            'artist': 'Lil Nas X & Jack Harlow',
            'album': 'Montero',
            'genre': '嘻哈',
            'year': 2021,
            'duration': '3:32',
            'description': 'Lil Nas X和Jack Harlow合作单曲',
            'cover_url': 'https://p2.music.126.net/6y-UleORITEDbvrf_B8gJg==/109951167496319563.jpg'
        },
        {
            'title': 'Cold Heart (PNAU Remix)',
            'artist': 'Elton John & Dua Lipa',
            'album': 'The Lockdown Sessions',
            'genre': '流行',
            'year': 2021,
            'duration': '3:22',
            'description': 'Elton John和Dua Lipa合作单曲',
            'cover_url': 'https://p2.music.126.net/7iB2x9D2zFj4r0S7Q7X4aA==/109951163087170914.jpg'
        },
        {
            'title': 'Heat Waves',
            'artist': 'Glass Animals',
            'album': 'Dreamland',
            'genre': '电子',
            'year': 2020,
            'duration': '3:59',
            'description': 'Glass Animals热门单曲',
            'cover_url': 'https://p2.music.126.net/6tZ5yQk2j1X6G0L0i7K7jQ==/109951163087170914.jpg'
        },
    ]
    
    created_songs = []
    for song_data in songs_data:
        song, created = Song.objects.get_or_create(
            title=song_data['title'],
            artist=song_data['artist'],
            defaults=song_data
        )
        created_songs.append(song)
    return created_songs

# 创建测试评分
def create_test_ratings(users, songs):
    # 为每个用户创建10+条评分
    ratings_data = [
        # user1的评分
        [(0, 0, 5), (0, 1, 4), (0, 2, 5), (0, 3, 4), (0, 4, 3), (0, 5, 5), (0, 6, 4), (0, 7, 5), (0, 8, 4), (0, 9, 5), (0, 10, 4)],
        # user2的评分
        [(1, 0, 4), (1, 1, 5), (1, 2, 4), (1, 3, 5), (1, 4, 4), (1, 5, 3), (1, 6, 5), (1, 7, 4), (1, 8, 5), (1, 9, 4), (1, 10, 5)],
        # user3的评分
        [(2, 0, 5), (2, 1, 4), (2, 2, 3), (2, 3, 4), (2, 4, 5), (2, 5, 4), (2, 6, 3), (2, 7, 4), (2, 8, 5), (2, 9, 4), (2, 10, 3)],
    ]
    
    for user_idx, song_idx, score in sum(ratings_data, []):
        if user_idx < len(users) and song_idx < len(songs):
            Rating.objects.get_or_create(
                user=users[user_idx],
                song=songs[song_idx],
                defaults={'score': score}
            )

if __name__ == '__main__':
    print('Creating test users...')
    users = create_test_users()
    print(f'Created {len(users)} users')
    
    print('Creating songs...')
    songs = create_songs()
    print(f'Created {len(songs)} songs')
    
    print('Creating test ratings...')
    create_test_ratings(users, songs)
    print('Test ratings created')
    
    print('Initialization completed!')
