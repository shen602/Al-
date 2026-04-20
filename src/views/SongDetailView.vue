<template>
  <div class="song-detail-container">
    <el-breadcrumb separator="/">
      <el-breadcrumb-item><a href="/">首页</a></el-breadcrumb-item>
      <el-breadcrumb-item>{{ song.title }}</el-breadcrumb-item>
    </el-breadcrumb>

    <div class="song-detail-content">
      <div class="song-info-section">
        <div class="cover-wrapper">
          <img :src="song.cover_url" :alt="song.title" class="song-detail-cover" @error="handleImageError" />
          <div class="cover-overlay">
            <span class="genre-badge">{{ song.genre }}</span>
          </div>
        </div>
        <div class="song-detail-info">
          <h1>{{ song.title }}</h1>
          <p class="artist">{{ song.artist }}</p>
          <div class="song-meta">
            <span class="meta-item">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="10"/>
                <path d="M12 6v6l4 2"/>
              </svg>
              {{ song.duration }}
            </span>
            <span class="meta-item">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="3" y="3" width="18" height="18" rx="2"/>
                <path d="M3 9h18"/>
              </svg>
              {{ song.album }}
            </span>
            <span class="meta-item">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
                <line x1="16" y1="2" x2="16" y2="6"/>
                <line x1="8" y1="2" x2="8" y2="6"/>
                <line x1="3" y1="10" x2="21" y2="10"/>
              </svg>
              {{ song.year }}
            </span>
          </div>

          <div class="rating-section">
            <div class="avg-rating">
              <div class="rating-header">
                <span class="rating-label">平均评分</span>
                <span class="rating-score-large">{{ song.avg_rating.toFixed(1) }}</span>
              </div>
              <el-rate v-model="song.avg_rating" disabled show-score text-color="#ff9900" />
              <span class="rating-count">{{ song.rating_count }}人评价</span>
            </div>
            <div class="user-rating" v-if="userRating">
              <p>我的评分</p>
              <el-rate v-model="userRating.score" @change="handleRatingChange" size="large" />
            </div>
            <div class="user-rating" v-else>
              <p>点击评分</p>
              <el-rate v-model="newRating" @change="handleRatingChange" size="large" />
            </div>
          </div>
        </div>
      </div>

      <div class="song-description">
        <h3>歌曲简介</h3>
        <p>{{ song.description }}</p>
      </div>

      <div class="user-comments">
        <h3>用户评价</h3>
        <el-empty v-if="comments.length === 0" description="暂无评价" />
        <el-card v-for="comment in comments" :key="comment.id" class="comment-card">
          <div class="comment-header">
            <span class="comment-user">{{ comment.user.username }}</span>
            <el-rate v-model="comment.score" disabled />
          </div>
          <div class="comment-content">
            {{ comment.comment || '无评论内容' }}
          </div>
          <div class="comment-time">
            {{ comment.created_at }}
          </div>
        </el-card>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'
import { ElMessage } from 'element-plus'

const route = useRoute()
const songId = route.params.id

const song = ref({
  title: '',
  artist: '',
  album: '',
  genre: '',
  year: '',
  duration: '',
  description: '',
  cover_url: '',
  avg_rating: 0,
  rating_count: 0
})

const userRating = ref(null)
const newRating = ref(0)
const comments = ref([])

const fetchSongDetail = async () => {
  try {
    const response = await axios.get(`/api/songs/${songId}/`, {
      headers: {
        'Authorization': `Token ${localStorage.getItem('token')}`
      }
    })
    song.value = response.data
  } catch (error) {
    console.error('获取歌曲详情失败:', error)
  }
}

const fetchUserRating = async () => {
  try {
    const response = await axios.get('/api/my-ratings/', {
      params: { song_id: songId },
      headers: {
        'Authorization': `Token ${localStorage.getItem('token')}`
      }
    })
    const results = response.data.results || response.data
    if (Array.isArray(results) && results.length > 0) {
      userRating.value = results[0]
    }
  } catch (error) {
    console.error('获取用户评分失败:', error)
  }
}

const fetchComments = async () => {
  try {
    const response = await axios.get('/api/ratings/', {
      params: { song_id: songId },
      headers: {
        'Authorization': `Token ${localStorage.getItem('token')}`
      }
    })
    comments.value = response.data.results || response.data || []
  } catch (error) {
    console.error('获取评论失败:', error)
    comments.value = []
  }
}

const handleRatingChange = async (value) => {
  try {
    if (userRating.value) {
      // 更新评分
      await axios.put(`/api/ratings/${userRating.value.id}/`, {
        song: songId,
        score: value
      }, {
        headers: {
          'Authorization': `Token ${localStorage.getItem('token')}`
        }
      })
      ElMessage.success('评分更新成功')
    } else {
      // 新增评分
      await axios.post('/api/ratings/', {
        song: songId,
        score: value
      }, {
        headers: {
          'Authorization': `Token ${localStorage.getItem('token')}`
        }
      })
      ElMessage.success('评分成功')
    }
    // 重新获取数据
    fetchSongDetail()
    fetchUserRating()
    fetchComments()
  } catch (error) {
    ElMessage.error('评分失败')
  }
}

const handleImageError = (e) => {
  e.target.src = 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" width="400" height="400"%3E%3Crect fill="%23f0f0f0" width="400" height="400"/%3E%3Ctext fill="%23999" x="50%25" y="50%25" text-anchor="middle" dy=".3em" font-size="20"%3E暂无封面%3C/text%3E%3C/svg%3E'
}

onMounted(() => {
  fetchSongDetail()
  fetchUserRating()
  fetchComments()
})
</script>

<style scoped>
.song-detail-container {
  padding: var(--space-8) var(--space-5);
  max-width: 1400px;
  margin: 0 auto;
  background: var(--color-neutral-50);
}

.song-detail-content {
  margin-top: var(--space-8);
}

.song-info-section {
  display: flex;
  margin-bottom: var(--space-12);
  gap: var(--space-12);
  background: var(--color-white);
  padding: var(--space-8);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-2);
}

.cover-wrapper {
  position: relative;
  flex-shrink: 0;
}

.song-detail-cover {
  width: 280px;
  height: 280px;
  border-radius: var(--radius-md);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
  object-fit: cover;
}

.cover-overlay {
  position: absolute;
  top: var(--space-4);
  right: var(--space-4);
}

.genre-badge {
  display: inline-block;
  padding: var(--space-2) var(--space-4);
  background: rgba(64, 158, 255, 0.9);
  color: white;
  border-radius: 20px;
  font-size: var(--text-sm);
  font-weight: 600;
  backdrop-filter: blur(10px);
}

.song-detail-info {
  flex: 1;
}

.song-detail-info h1 {
  margin: 0 0 var(--space-3) 0;
  font-size: 36px;
  color: var(--color-neutral-900);
  font-weight: 700;
}

.artist {
  margin: 0 0 var(--space-6) 0;
  font-size: var(--text-xl);
  color: var(--color-neutral-600);
  font-weight: 500;
}

.song-meta {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-6);
  margin-bottom: var(--space-8);
  padding: var(--space-5);
  background: var(--color-neutral-50);
  border-radius: var(--radius-md);
}

.meta-item {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  color: var(--color-neutral-600);
  font-size: var(--text-sm);
  font-weight: 500;
}

.meta-item svg {
  color: var(--color-primary);
}

.rating-section {
  display: flex;
  gap: var(--space-12);
  padding: var(--space-6);
  background: linear-gradient(135deg, rgba(64, 158, 255, 0.05) 0%, rgba(103, 194, 58, 0.05) 100%);
  border-radius: var(--radius-md);
}

.avg-rating {
  flex: 1;
}

.rating-header {
  display: flex;
  align-items: baseline;
  gap: var(--space-3);
  margin-bottom: var(--space-3);
}

.rating-label {
  font-size: var(--text-sm);
  color: var(--color-neutral-600);
  font-weight: 500;
}

.rating-score-large {
  font-size: 48px;
  font-weight: 700;
  color: var(--color-primary);
  line-height: 1;
}

.rating-count {
  margin-left: var(--space-3);
  color: var(--color-neutral-500);
  font-size: var(--text-sm);
}

.user-rating {
  flex: 1;
  padding: var(--space-5);
  background: var(--color-white);
  border-radius: var(--radius-md);
  border: 2px dashed var(--color-neutral-300);
}

.user-rating p {
  margin: 0 0 var(--space-3) 0;
  color: var(--color-neutral-700);
  font-size: var(--text-base);
  font-weight: 600;
}

.song-description {
  margin-bottom: var(--space-12);
  padding: var(--space-8);
  background: var(--color-white);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-1);
  border-left: 4px solid var(--color-primary);
}

.song-description h3 {
  margin: 0 0 var(--space-4) 0;
  font-size: var(--text-xl);
  color: var(--color-neutral-900);
  font-weight: 600;
}

.song-description p {
  margin: 0;
  line-height: 1.8;
  color: var(--color-neutral-600);
  font-size: var(--text-base);
}

.user-comments {
  background: var(--color-white);
  padding: var(--space-8);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-1);
}

.user-comments h3 {
  margin: 0 0 var(--space-6) 0;
  font-size: var(--text-xl);
  color: var(--color-neutral-900);
  font-weight: 600;
}

.comment-card {
  margin-bottom: var(--space-4);
  border: 1px solid var(--color-neutral-200);
  border-radius: var(--radius-md);
  transition: all 0.2s ease;
}

.comment-card:hover {
  box-shadow: var(--shadow-2);
  border-color: var(--color-primary);
}

.comment-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-3);
}

.comment-user {
  font-weight: 600;
  color: var(--color-neutral-900);
  font-size: var(--text-base);
}

.comment-content {
  margin-bottom: var(--space-3);
  line-height: 1.6;
  color: var(--color-neutral-600);
  font-size: var(--text-base);
}

.comment-time {
  font-size: var(--text-xs);
  color: var(--color-neutral-500);
  text-align: right;
}
</style>