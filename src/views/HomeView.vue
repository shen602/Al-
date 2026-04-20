<template>
  <div class="home-container">
    <!-- 推荐区域 -->
    <div class="recommendation-section">
      <div class="section-title">
        <h2>为你推荐</h2>
        <p>基于你的音乐品味精心挑选</p>
      </div>
      <el-carousel v-if="recommendations.length > 0" :interval="5000" type="card" height="220px">
        <el-carousel-item v-for="song in recommendations" :key="song.id">
          <div class="recommendation-card" @click="navigateToDetail(song.id)">
            <img :src="song.cover_url" :alt="song.title" class="song-cover" @error="handleImageError" />
            <div class="song-info">
              <h3>{{ song.title }}</h3>
              <p class="artist-name">{{ song.artist }}</p>
              <div class="song-meta">
                <span class="genre-tag">{{ song.genre }}</span>
                <div class="song-rating">
                  <el-rate v-model="song.avg_rating" disabled show-score text-color="#ff9900" score-template="{value}" />
                </div>
              </div>
            </div>
          </div>
        </el-carousel-item>
      </el-carousel>
      <el-empty v-else description="暂无推荐，快去评分一些歌曲吧" />
    </div>

    <!-- 歌曲列表区域 -->
    <div class="songs-section">
      <div class="section-header">
        <div class="section-title">
          <h2>全部歌曲</h2>
          <p>探索更多精彩音乐</p>
        </div>
        <div class="filter-container">
          <el-select v-model="selectedGenre" placeholder="按类型筛选" @change="handleGenreFilter" size="large">
            <el-option label="全部" value="" />
            <el-option label="流行" value="流行" />
            <el-option label="摇滚" value="摇滚" />
            <el-option label="民谣" value="民谣" />
            <el-option label="电子" value="电子" />
            <el-option label="古典" value="古典" />
            <el-option label="R&B" value="R&B" />
            <el-option label="嘻哈" value="嘻哈" />
          </el-select>
        </div>
      </div>
      
      <div class="songs-grid">
        <div v-if="loading" class="loading-container">
          <el-icon class="is-loading" :size="40"><Loading /></el-icon>
          <p>加载中...</p>
        </div>
        <el-empty v-else-if="songs.length === 0" description="暂无歌曲数据" />
        <el-card v-else v-for="song in songs" :key="song.id" class="song-card" @click="navigateToDetail(song.id)">
          <img :src="song.cover_url" :alt="song.title" class="song-card-cover" @error="handleImageError" />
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

      <!-- 分页 -->
      <div class="pagination-container">
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :page-sizes="[10, 12, 20]"
          layout="total, sizes, prev, pager, next, jumper"
          :total="total"
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import axios from 'axios'
import { Loading } from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()

const recommendations = ref([])
const songs = ref([])
const selectedGenre = ref('')
const currentPage = ref(1)
const pageSize = ref(12)
const total = ref(0)
const loading = ref(false)

const fetchRecommendations = async () => {
  try {
    const response = await axios.get('/api/recommendations/', {
      headers: {
        'Authorization': `Token ${localStorage.getItem('token')}`
      }
    })
    recommendations.value = response.data.slice(0, 4)
  } catch (error) {
    console.error('获取推荐失败:', error)
  }
}

const fetchSongs = async () => {
  loading.value = true
  try {
    const token = localStorage.getItem('token')
    console.log('当前登录状态:', { token: token ? '存在' : '不存在' })
    
    if (!token) {
      console.error('用户未登录')
      songs.value = []
      total.value = 0
      return
    }

    const params = {
      page: currentPage.value,
      page_size: pageSize.value
    }

    if (selectedGenre.value) {
      params.genre = selectedGenre.value
    }

    if (route.query.search) {
      params.search = route.query.search
    }

    console.log('获取歌曲列表请求参数:', params)
    const response = await axios.get('/api/songs/', {
      params,
      headers: {
        'Authorization': `Token ${token}`
      }
    })
    console.log('获取歌曲列表响应:', response.data)

    songs.value = response.data.results || []
    total.value = response.data.count || 0
  } catch (error) {
    console.error('获取歌曲列表失败:', error)
    console.error('错误详情:', error.response?.data)
    songs.value = []
    total.value = 0
  } finally {
    loading.value = false
  }
}

const navigateToDetail = (songId) => {
  router.push(`/song/${songId}`)
}

const handleGenreFilter = () => {
  currentPage.value = 1
  fetchSongs()
}

const handleSizeChange = (size) => {
  pageSize.value = size
  fetchSongs()
}

const handleCurrentChange = (page) => {
  currentPage.value = page
  fetchSongs()
}

const handleImageError = (e) => {
  e.target.src = 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" width="200" height="200"%3E%3Crect fill="%23f0f0f0" width="200" height="200"/%3E%3Ctext fill="%23999" x="50%25" y="50%25" text-anchor="middle" dy=".3em"%3E暂无封面%3C/text%3E%3C/svg%3E'
}

onMounted(() => {
  fetchRecommendations()
  fetchSongs()
})

watch(() => route.query.search, () => {
  currentPage.value = 1
  fetchSongs()
})
</script>

<style scoped>
.home-container {
  padding: var(--space-8) var(--space-5);
  max-width: 1400px;
  margin: 0 auto;
  background: #f5f7fa;
  min-height: 100vh;
}

.recommendation-section {
  margin-bottom: var(--space-16);
  padding: var(--space-8);
  background: linear-gradient(135deg, rgba(64, 158, 255, 0.05) 0%, rgba(103, 194, 58, 0.05) 100%);
  border-radius: var(--radius-md);
}

.section-title h2 {
  margin: 0 0 var(--space-2) 0;
  font-size: var(--text-2xl);
  color: var(--color-neutral-900);
  font-weight: 600;
}

.section-title p {
  margin: 0;
  font-size: var(--text-sm);
  color: var(--color-neutral-500);
}

.recommendation-card {
  display: flex;
  align-items: center;
  padding: var(--space-6);
  background: #ffffff;
  border-radius: var(--radius-md);
  border: 2px solid #e4e7ed;
  cursor: pointer;
  transition: all 0.3s ease;
  height: 100%;
  box-shadow: 0 4px 16px 0 rgba(0, 0, 0, 0.12);
}

.recommendation-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 32px rgba(64, 158, 255, 0.25);
  border-color: var(--color-primary);
}

.song-cover {
  width: 140px;
  height: 140px;
  border-radius: var(--radius-md);
  margin-right: var(--space-6);
  object-fit: cover;
  box-shadow: var(--shadow-2);
}

.song-info {
  flex: 1;
}

.song-info h3 {
  margin: 0 0 var(--space-2) 0;
  font-size: var(--text-xl);
  color: var(--color-neutral-900);
  font-weight: 600;
}

.artist-name {
  margin: 0 0 var(--space-4) 0;
  color: var(--color-neutral-600);
  font-size: var(--text-base);
}

.song-meta {
  display: flex;
  align-items: center;
  gap: var(--space-4);
}

.genre-tag {
  display: inline-block;
  padding: var(--space-1) var(--space-3);
  background: var(--color-primary);
  color: white;
  border-radius: 12px;
  font-size: var(--text-xs);
  font-weight: 500;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: var(--space-6);
}

.songs-section {
  background: var(--color-white);
  padding: var(--space-8);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-1);
}

.songs-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: var(--space-6);
  margin-bottom: var(--space-8);
}

.song-card {
  cursor: pointer;
  transition: all 0.3s ease;
  border: 1px solid #e4e7ed;
  border-radius: var(--radius-md);
  overflow: hidden;
  background: #ffffff;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.08);
}

.song-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.12);
  border-color: var(--color-primary);
}

.song-card-cover {
  width: 100%;
  height: 180px;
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
  margin: 0 0 var(--space-3) 0;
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

.pagination-container {
  display: flex;
  justify-content: center;
  margin-top: var(--space-8);
}

.loading-container {
  grid-column: 1 / -1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--space-16);
  color: var(--color-neutral-500);
}

.loading-container p {
  margin-top: var(--space-4);
  font-size: var(--text-base);
}
</style>