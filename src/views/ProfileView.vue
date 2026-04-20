<template>
  <div class="profile-container">
    <div class="user-info-card">
      <div class="user-avatar">
        <el-avatar :size="100" :icon="UserFilled">
          <svg viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/>
          </svg>
        </el-avatar>
      </div>
      <div class="user-info">
        <h2>{{ user.username }}</h2>
        <p class="register-date">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
            <line x1="16" y1="2" x2="16" y2="6"/>
            <line x1="8" y1="2" x2="8" y2="6"/>
            <line x1="3" y1="10" x2="21" y2="10"/>
          </svg>
          注册时间: {{ user.date_joined }}
        </p>
        <div class="user-stats">
          <div class="stat-item">
            <div class="stat-icon" style="background: linear-gradient(135deg, #409EFF 0%, #5a9cf8 100%);">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="white">
                <path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/>
              </svg>
            </div>
            <span class="stat-value">{{ userStats.rating_count }}</span>
            <span class="stat-label">已评分歌曲</span>
          </div>
          <div class="stat-item">
            <div class="stat-icon" style="background: linear-gradient(135deg, #67C23A 0%, #85d257 100%);">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="white">
                <path d="M9 18V5l12-2v11M9 18c0 1.66-1.34 3-3 3s-3-1.34-3-3 1.34-3 3-3 3 1.34 3 3zm12-2c0 1.66-1.34 3-3 3s-3-1.34-3-3 1.34-3 3-3 3 1.34 3 3z"/>
              </svg>
            </div>
            <span class="stat-value">{{ userStats.avg_rating.toFixed(1) }}</span>
            <span class="stat-label">平均评分</span>
          </div>
          <div class="stat-item">
            <div class="stat-icon" style="background: linear-gradient(135deg, #E6A23C 0%, #f0b44d 100%);">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="white">
                <path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/>
              </svg>
            </div>
            <span class="stat-value">{{ userStats.recommendation_count }}</span>
            <span class="stat-label">今日推荐</span>
          </div>
        </div>
      </div>
      <el-button type="danger" @click="handleLogout" class="logout-button" size="large">退出登录</el-button>
    </div>

    <el-tabs v-model="activeTab" class="profile-tabs">
      <el-tab-pane label="我的评分" name="ratings">
        <el-table :data="myRatings" style="width: 100%">
          <el-table-column prop="song.title" label="歌曲" width="200">
            <template #default="scope">
              <a href="javascript:void(0)" @click="navigateToSong(scope.row.song.id)">{{ scope.row.song.title }}</a>
            </template>
          </el-table-column>
          <el-table-column prop="song.artist" label="歌手" width="150" />
          <el-table-column prop="song.genre" label="类型" width="100" />
          <el-table-column label="评分" width="150">
            <template #default="scope">
              <el-rate v-model="scope.row.score" @change="handleRatingUpdate(scope.row.id, $event)" />
            </template>
          </el-table-column>
          <el-table-column label="评分时间" width="180">
            <template #default="scope">
              {{ new Date(scope.row.created_at).toLocaleString() }}
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>
      <el-tab-pane label="推荐历史" name="recommendations">
        <div class="recommendation-history">
          <el-empty v-if="recommendationHistory.length === 0" description="暂无推荐历史" />
          <div class="recommendation-grid" v-else>
            <el-card v-for="song in recommendationHistory" :key="song.id" class="song-card" @click="navigateToSong(song.id)">
              <img :src="song.cover_url" :alt="song.title" class="song-card-cover" />
              <div class="song-card-info">
                <h3>{{ song.title }}</h3>
                <p>{{ song.artist }}</p>
                <div class="song-card-rating">
                  <el-rate v-model="song.avg_rating" disabled />
                  <span>{{ song.avg_rating.toFixed(1) }}</span>
                </div>
              </div>
            </el-card>
          </div>
        </div>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import { UserFilled } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const router = useRouter()
const activeTab = ref('ratings')

const user = ref({
  username: '',
  date_joined: ''
})

const userStats = ref({
  rating_count: 0,
  avg_rating: 0,
  recommendation_count: 0
})

const myRatings = ref([])
const recommendationHistory = ref([])

const fetchUserInfo = async () => {
  try {
    // 这里简化处理，实际应该从API获取用户信息
    user.value = {
      username: localStorage.getItem('username') || '',
      date_joined: '2024-01-01 00:00:00'
    }
  } catch (error) {
    console.error('获取用户信息失败:', error)
  }
}

const fetchUserStats = async () => {
  try {
    // 这里简化处理，实际应该从API获取统计信息
    userStats.value = {
      rating_count: 15,
      avg_rating: 4.2,
      recommendation_count: 8
    }
  } catch (error) {
    console.error('获取用户统计信息失败:', error)
  }
}

const fetchMyRatings = async () => {
  try {
    const token = localStorage.getItem('token')
    console.log('Token:', token ? '存在' : '不存在')

    const response = await axios.get('/api/my-ratings/', {
      headers: {
        'Authorization': `Token ${token}`
      }
    })
    console.log('API响应:', response.data)
    // 直接使用响应数据，因为后端不再使用分页
    myRatings.value = Array.isArray(response.data) ? response.data : []
    console.log('我的评分数据:', myRatings.value)
  } catch (error) {
    console.error('获取我的评分失败:', error)
    console.error('错误详情:', error.response?.data)
    myRatings.value = []
  }
}

const fetchRecommendationHistory = async () => {
  try {
    const response = await axios.get('/api/recommendations/', {
      headers: {
        'Authorization': `Token ${localStorage.getItem('token')}`
      }
    })
    recommendationHistory.value = response.data
  } catch (error) {
    console.error('获取推荐历史失败:', error)
  }
}

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('username')
  router.push('/login')
}

const navigateToSong = (songId) => {
  router.push(`/song/${songId}`)
}

const handleRatingUpdate = async (ratingId, score) => {
  try {
    // 找到对应的评分记录获取song信息
    const rating = myRatings.value.find(r => r.id === ratingId)
    if (!rating) return

    await axios.put(`/api/ratings/${ratingId}/`, {
      song: rating.song.id,
      score: score
    }, {
      headers: {
        'Authorization': `Token ${localStorage.getItem('token')}`
      }
    })
    ElMessage.success('评分更新成功')
  } catch (error) {
    ElMessage.error('评分更新失败')
  }
}

onMounted(() => {
  fetchUserInfo()
  fetchUserStats()
  fetchMyRatings()
  fetchRecommendationHistory()
})
</script>

<style scoped>
.profile-container {
  padding: var(--space-8) var(--space-5);
  max-width: 1400px;
  margin: 0 auto;
  background: #f5f7fa;
  min-height: 100vh;
}

.user-info-card {
  display: flex;
  align-items: center;
  background: linear-gradient(135deg, rgba(64, 158, 255, 0.05) 0%, rgba(103, 194, 58, 0.05) 100%);
  border-radius: var(--radius-md);
  padding: var(--space-12);
  margin-bottom: var(--space-8);
  box-shadow: var(--shadow-2);
  border: 1px solid var(--color-neutral-200);
  position: relative;
  overflow: hidden;
}

.user-info-card::before {
  content: '';
  position: absolute;
  top: -50%;
  right: -10%;
  width: 300px;
  height: 300px;
  background: var(--color-primary);
  opacity: 0.03;
  border-radius: 50%;
}

.user-avatar {
  margin-right: var(--space-8);
  position: relative;
  z-index: 1;
}

.user-avatar :deep(.el-avatar) {
  background: linear-gradient(135deg, var(--color-primary) 0%, #5a9cf8 100%);
  box-shadow: 0 8px 24px rgba(64, 158, 255, 0.3);
}

.user-info {
  flex: 1;
  position: relative;
  z-index: 1;
}

.user-info h2 {
  margin: 0 0 var(--space-2) 0;
  font-size: 28px;
  color: var(--color-neutral-900);
  font-weight: 700;
}

.register-date {
  margin: 0 0 var(--space-6) 0;
  color: var(--color-neutral-500);
  font-size: var(--text-sm);
  display: flex;
  align-items: center;
  gap: var(--space-2);
}

.user-stats {
  display: flex;
  gap: var(--space-8);
}

.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: var(--space-5);
  background: var(--color-white);
  border-radius: var(--radius-md);
  min-width: 120px;
  box-shadow: var(--shadow-1);
  transition: all 0.3s ease;
}

.stat-item:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-2);
}

.stat-icon {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: var(--space-3);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.stat-value {
  display: block;
  font-size: 28px;
  font-weight: 700;
  color: var(--color-neutral-900);
  margin-bottom: var(--space-1);
}

.stat-label {
  font-size: var(--text-sm);
  color: var(--color-neutral-600);
  font-weight: 500;
}

.logout-button {
  margin-left: auto;
  position: relative;
  z-index: 1;
}

.profile-tabs {
  background: var(--color-white);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-1);
  padding: var(--space-6);
  border: 1px solid var(--color-neutral-200);
}

.recommendation-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: var(--space-6);
  margin-top: var(--space-5);
}

.song-card {
  cursor: pointer;
  transition: all 0.3s ease;
  border: 1px solid var(--color-neutral-200);
  border-radius: var(--radius-md);
  overflow: hidden;
}

.song-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.12);
  border-color: var(--color-primary);
}

.song-card-cover {
  width: 100%;
  height: 180px;
  border-radius: var(--radius-md) var(--radius-md) 0 0;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.song-card:hover .song-card-cover {
  transform: scale(1.05);
}

.song-card-info {
  padding: var(--space-4);
}

.song-card-info h3 {
  margin: 0 0 var(--space-2) 0;
  font-size: var(--text-base);
  color: var(--color-neutral-900);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-weight: 600;
}

.song-card-info p {
  margin: 0 0 var(--space-2) 0;
  color: var(--color-neutral-600);
  font-size: var(--text-sm);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.song-card-rating {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.song-card-rating span {
  font-size: var(--text-sm);
  color: var(--color-neutral-500);
  font-weight: 600;
}
</style>