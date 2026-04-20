<template>
  <div class="discover-container">
    <div class="page-header">
      <h2>发现音乐</h2>
      <p>探索不同风格的音乐世界</p>
    </div>
    <div class="discover-content">
      <div class="genre-section">
        <h3>按类型探索</h3>
        <div class="genre-tags">
          <div
            v-for="(genre, index) in genres"
            :key="genre"
            class="genre-card"
            :class="`genre-${index % 4}`"
            @click="handleGenreClick(genre)"
          >
            <div class="genre-icon">
              <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="10"/>
                <path d="M12 6v6l4 2"/>
              </svg>
            </div>
            <span class="genre-name">{{ genre }}</span>
          </div>
        </div>
      </div>

      <div class="popular-section">
        <h3>热门歌曲</h3>
        <el-empty v-if="popularSongs.length === 0" description="暂无热门歌曲" />
        <div v-else class="popular-grid">
          <el-card v-for="song in popularSongs" :key="song.id" class="song-card" @click="navigateToDetail(song.id)">
            <div class="song-card-image">
              <img :src="song.cover_url" :alt="song.title" class="song-card-cover" />
              <div class="play-overlay">
                <svg width="48" height="48" viewBox="0 0 24 24" fill="white">
                  <path d="M8 5v14l11-7z"/>
                </svg>
              </div>
            </div>
            <div class="song-card-info">
              <h4>{{ song.title }}</h4>
              <p>{{ song.artist }}</p>
              <div class="song-card-rating">
                <el-rate v-model="song.avg_rating" disabled size="small" />
                <span>{{ song.avg_rating.toFixed(1) }}</span>
              </div>
            </div>
          </el-card>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const router = useRouter()

const genres = ['流行', '摇滚', '民谣', '电子', '古典', 'R&B', '嘻哈']
const popularSongs = ref([])

const fetchPopularSongs = async () => {
  try {
    const response = await axios.get('/api/songs/popular/', {
      headers: {
        'Authorization': `Token ${localStorage.getItem('token')}`
      }
    })
    popularSongs.value = response.data
  } catch (error) {
    console.error('获取热门歌曲失败:', error)
  }
}

const handleGenreClick = (genre) => {
  router.push({ path: '/', query: { genre } })
}

const navigateToDetail = (songId) => {
  router.push(`/song/${songId}`)
}

onMounted(() => {
  fetchPopularSongs()
})
</script>

<style scoped>
.discover-container {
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

.discover-content {
  display: flex;
  flex-direction: column;
  gap: var(--space-16);
}

.genre-section {
  background: var(--color-white);
  padding: var(--space-8);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-1);
}

.genre-section h3,
.popular-section h3 {
  margin: 0 0 var(--space-6) 0;
  font-size: var(--text-xl);
  color: var(--color-neutral-900);
  font-weight: 600;
}

.genre-tags {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(160px, 1fr));
  gap: var(--space-4);
}

.genre-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--space-6);
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: all 0.3s ease;
  border: 2px solid transparent;
  background: var(--color-neutral-50);
}

.genre-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-2);
}

.genre-0 {
  background: linear-gradient(135deg, rgba(64, 158, 255, 0.1) 0%, rgba(64, 158, 255, 0.05) 100%);
}

.genre-0:hover {
  border-color: var(--color-primary);
}

.genre-1 {
  background: linear-gradient(135deg, rgba(103, 194, 58, 0.1) 0%, rgba(103, 194, 58, 0.05) 100%);
}

.genre-1:hover {
  border-color: var(--color-secondary);
}

.genre-2 {
  background: linear-gradient(135deg, rgba(230, 162, 60, 0.1) 0%, rgba(230, 162, 60, 0.05) 100%);
}

.genre-2:hover {
  border-color: var(--color-warning);
}

.genre-3 {
  background: linear-gradient(135deg, rgba(245, 108, 108, 0.1) 0%, rgba(245, 108, 108, 0.05) 100%);
}

.genre-3:hover {
  border-color: var(--color-error);
}

.genre-icon {
  width: 56px;
  height: 56px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: var(--space-3);
  border-radius: 50%;
  background: white;
  box-shadow: var(--shadow-1);
}

.genre-name {
  font-size: var(--text-base);
  font-weight: 600;
  color: var(--color-neutral-900);
}

.popular-section {
  background: var(--color-white);
  padding: var(--space-8);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-1);
}

.popular-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: var(--space-6);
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

.song-card-image {
  position: relative;
  overflow: hidden;
}

.song-card-cover {
  width: 100%;
  height: 180px;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.song-card:hover .song-card-cover {
  transform: scale(1.1);
}

.play-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.song-card:hover .play-overlay {
  opacity: 1;
}

.song-card-info {
  padding: var(--space-4);
}

.song-card-info h4 {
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
</style>