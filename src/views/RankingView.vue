<template>
  <div class="ranking-container">
    <div class="page-header">
      <h2>歌曲排行榜</h2>
      <p>最受欢迎的音乐作品</p>
    </div>
    <el-empty v-if="rankingSongs.length === 0" description="暂无排行数据" />
    <div v-else class="ranking-content">
      <el-table :data="rankingSongs" style="width: 100%" :row-class-name="tableRowClassName">
        <el-table-column label="排名" width="100" align="center">
          <template #default="scope">
            <div class="rank-badge" :class="{ 'top-three': scope.$index < 3 }">
              <span class="rank-number">{{ scope.$index + 1 }}</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column label="歌曲" min-width="300">
          <template #default="scope">
            <div class="song-info">
              <img :src="scope.row.cover_url" :alt="scope.row.title" class="song-cover-small" />
              <div class="song-details">
                <div class="song-name">
                  <a href="javascript:void(0)" @click="navigateToDetail(scope.row.id)">{{ scope.row.title }}</a>
                </div>
                <div class="song-artist">{{ scope.row.artist }}</div>
              </div>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="genre" label="类型" width="120" align="center">
          <template #default="scope">
            <span class="genre-tag">{{ scope.row.genre }}</span>
          </template>
        </el-table-column>
        <el-table-column label="评分" width="200" align="center">
          <template #default="scope">
            <div class="rating-info">
              <el-rate v-model="scope.row.avg_rating" disabled size="small" />
              <span class="rating-score">{{ scope.row.avg_rating.toFixed(1) }}</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="rating_count" label="评分人数" width="120" align="center">
          <template #default="scope">
            <span class="rating-count">{{ scope.row.rating_count }}</span>
          </template>
        </el-table-column>
      </el-table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const router = useRouter()
const rankingSongs = ref([])

const fetchRankingSongs = async () => {
  try {
    const response = await axios.get('/api/songs/popular/', {
      params: { limit: 50 },
      headers: {
        'Authorization': `Token ${localStorage.getItem('token')}`
      }
    })
    rankingSongs.value = response.data
  } catch (error) {
    console.error('获取排行榜失败:', error)
  }
}

const navigateToDetail = (songId) => {
  router.push(`/song/${songId}`)
}

const tableRowClassName = ({ rowIndex }) => {
  if (rowIndex < 3) {
    return 'top-row'
  }
  return ''
}

onMounted(() => {
  fetchRankingSongs()
})
</script>

<style scoped>
.ranking-container {
  padding: var(--space-8) var(--space-5);
  max-width: 1400px;
  margin: 0 auto;
  background: #f5f7fa;
  min-height: 100vh;
}

.page-header {
  margin-bottom: var(--space-12);
  text-align: center;
}

.page-header h2 {
  margin: 0 0 var(--space-2) 0;
  font-size: 36px;
  color: var(--color-neutral-900);
  font-weight: 700;
}

.page-header p {
  margin: 0;
  font-size: var(--text-lg);
  color: var(--color-neutral-600);
}

.ranking-content {
  background: var(--color-white);
  padding: var(--space-8);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-1);
}

.ranking-content :deep(.el-table) {
  font-size: var(--text-base);
}

.ranking-content :deep(.top-row) {
  background: linear-gradient(90deg, rgba(64, 158, 255, 0.05) 0%, transparent 100%);
}

.rank-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: var(--color-neutral-200);
  transition: all 0.3s ease;
}

.rank-number {
  font-size: var(--text-lg);
  font-weight: 700;
  color: var(--color-neutral-600);
}

.rank-badge.top-three {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  box-shadow: 0 4px 12px rgba(255, 215, 0, 0.3);
}

.rank-badge.top-three .rank-number {
  color: white;
  font-size: var(--text-xl);
}

.song-info {
  display: flex;
  align-items: center;
  gap: var(--space-4);
}

.song-cover-small {
  width: 56px;
  height: 56px;
  border-radius: var(--radius-sm);
  object-fit: cover;
  box-shadow: var(--shadow-1);
  transition: transform 0.3s ease;
}

.song-info:hover .song-cover-small {
  transform: scale(1.1);
}

.song-details {
  flex: 1;
}

.song-name a {
  color: var(--color-neutral-900);
  text-decoration: none;
  font-size: var(--text-base);
  font-weight: 600;
  transition: color 0.2s ease;
}

.song-name a:hover {
  color: var(--color-primary);
}

.song-artist {
  margin-top: var(--space-1);
  font-size: var(--text-sm);
  color: var(--color-neutral-500);
}

.genre-tag {
  display: inline-block;
  padding: var(--space-1) var(--space-3);
  background: linear-gradient(135deg, var(--color-primary) 0%, #5a9cf8 100%);
  color: white;
  border-radius: 12px;
  font-size: var(--text-xs);
  font-weight: 600;
}

.rating-info {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  justify-content: center;
}

.rating-score {
  font-size: var(--text-base);
  color: var(--color-primary);
  font-weight: 700;
  min-width: 32px;
}

.rating-count {
  font-size: var(--text-base);
  color: var(--color-neutral-600);
  font-weight: 600;
}
</style>