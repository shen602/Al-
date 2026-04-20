<template>
  <el-container style="min-height: 100vh;">
    <el-header v-if="$route.name !== 'login' && $route.name !== 'register'">
      <div class="header-content">
        <div class="logo">音乐推荐系统</div>
        <el-menu :default-active="activeMenu" mode="horizontal" router>
          <el-menu-item index="/">首页</el-menu-item>
          <el-menu-item index="/discover">发现音乐</el-menu-item>
          <el-menu-item index="/ranking">排行榜</el-menu-item>
          <el-menu-item index="/profile">个人中心</el-menu-item>
        </el-menu>
        <div class="header-right">
          <el-input v-model="searchQuery" placeholder="搜索歌曲或歌手" style="width: 200px;">
            <template #append>
              <el-button @click="handleSearch"><el-icon><Search /></el-icon></el-button>
            </template>
          </el-input>
          <el-dropdown v-if="isLoggedIn">
            <span class="user-info">
              {{ username }}
              <el-icon><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item @click="handleLogout">退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
          <el-button v-else type="primary" @click="$router.push('/login')">登录</el-button>
        </div>
      </div>
    </el-header>
    <el-main style="background-color: #f5f7fa; padding: 0;">
      <router-view />
    </el-main>
  </el-container>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { Search, ArrowDown } from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()
const searchQuery = ref('')

const isLoggedIn = computed(() => {
  return localStorage.getItem('token') !== null
})

const username = computed(() => {
  return localStorage.getItem('username') || ''
})

const activeMenu = computed(() => {
  return route.path || '/'
})

const handleSearch = () => {
  if (searchQuery.value) {
    router.push({ path: '/', query: { search: searchQuery.value } })
  }
}

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('username')
  router.push('/login')
}

onMounted(() => {
  // 检查登录状态
  if (!isLoggedIn.value && route.path !== '/login' && route.path !== '/register') {
    router.push('/login')
  }
})
</script>

<style scoped>
.header-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 60px;
  padding: 0 var(--space-5);
  background-color: var(--color-white);
  box-shadow: var(--shadow-1);
}

.logo {
  font-size: var(--text-lg);
  font-weight: 600;
  color: var(--color-primary);
}

.header-right {
  display: flex;
  align-items: center;
  gap: var(--space-3);
}

.user-info {
  cursor: pointer;
  color: var(--color-neutral-600);
  display: flex;
  align-items: center;
  gap: var(--space-1);
}
</style>