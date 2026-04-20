<template>
  <div class="login-container">
    <div class="login-wrapper">
      <div class="login-illustration">
        <div class="music-icon">
          <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M9 18V5L21 3V16" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="6" cy="18" r="3" stroke="currentColor" stroke-width="2"/>
            <circle cx="18" cy="16" r="3" stroke="currentColor" stroke-width="2"/>
          </svg>
        </div>
        <h1>音乐推荐系统</h1>
        <p>发现你的专属音乐世界</p>
      </div>

      <el-card class="login-card" shadow="never">
        <template #header>
          <div class="card-header">
            <h2>欢迎回来</h2>
            <p>登录以继续探索音乐</p>
          </div>
        </template>
        <el-form :model="loginForm" :rules="loginRules" ref="loginFormRef" label-width="0">
          <el-form-item prop="username">
            <el-input v-model="loginForm.username" placeholder="用户名" size="large" prefix-icon="User" />
          </el-form-item>
          <el-form-item prop="password">
            <el-input v-model="loginForm.password" type="password" placeholder="密码" size="large" prefix-icon="Lock" show-password />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="handleLogin" size="large" style="width: 100%">登录</el-button>
          </el-form-item>
          <div class="form-footer">
            <span>还没有账号？</span>
            <el-button text type="primary" @click="$router.push('/register')">立即注册</el-button>
          </div>
        </el-form>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import { ElMessage } from 'element-plus'

const router = useRouter()
const loginFormRef = ref(null)

const loginForm = reactive({
  username: '',
  password: ''
})

const loginRules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' }
  ]
}

const handleLogin = async () => {
  if (!loginFormRef.value) return
  
  await loginFormRef.value.validate(async (valid) => {
    if (valid) {
      try {
        console.log('登录请求数据:', { username: loginForm.username, password: loginForm.password })
        const response = await axios.post('/api/login/', {
          username: loginForm.username,
          password: loginForm.password
        })
        console.log('登录响应:', response.data)
        localStorage.setItem('token', response.data.token)
        localStorage.setItem('username', loginForm.username)
        ElMessage.success('登录成功')
        router.push('/')
      } catch (error) {
        console.error('登录错误:', error)
        console.error('错误详情:', error.response?.data)
        ElMessage.error('登录失败，请检查用户名和密码')
      }
    }
  })
}
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  background:
    radial-gradient(circle at 20% 50%, rgba(64, 158, 255, 0.1) 0%, transparent 50%),
    radial-gradient(circle at 80% 80%, rgba(103, 194, 58, 0.1) 0%, transparent 50%),
    var(--color-neutral-50);
  position: relative;
  overflow: hidden;
}

.login-container::before {
  content: '';
  position: absolute;
  top: -50%;
  right: -10%;
  width: 500px;
  height: 500px;
  background: var(--color-primary);
  opacity: 0.05;
  border-radius: 50%;
}

.login-container::after {
  content: '';
  position: absolute;
  bottom: -30%;
  left: -5%;
  width: 400px;
  height: 400px;
  background: var(--color-secondary);
  opacity: 0.05;
  border-radius: 50%;
}

.login-wrapper {
  display: flex;
  gap: var(--space-16);
  align-items: center;
  max-width: 1000px;
  width: 100%;
  padding: var(--space-8);
  position: relative;
  z-index: 1;
}

.login-illustration {
  flex: 1;
  text-align: center;
  color: var(--color-neutral-900);
}

.music-icon {
  width: 120px;
  height: 120px;
  margin: 0 auto var(--space-8);
  background: linear-gradient(135deg, var(--color-primary) 0%, #5a9cf8 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 20px 60px rgba(64, 158, 255, 0.3);
  animation: float 3s ease-in-out infinite;
}

.music-icon svg {
  width: 60px;
  height: 60px;
  color: white;
}

@keyframes float {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-20px);
  }
}

.login-illustration h1 {
  font-size: var(--text-2xl);
  font-weight: 600;
  margin-bottom: var(--space-4);
  color: var(--color-neutral-900);
}

.login-illustration p {
  font-size: var(--text-lg);
  color: var(--color-neutral-600);
}

.login-card {
  width: 420px;
  border-radius: var(--radius-md);
  overflow: hidden;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.1);
  border: 1px solid var(--color-neutral-200);
  background: var(--color-white);
}

.card-header {
  text-align: center;
  padding: var(--space-4) 0;
}

.card-header h2 {
  margin: 0 0 var(--space-2) 0;
  font-size: var(--text-xl);
  color: var(--color-neutral-900);
}

.card-header p {
  margin: 0;
  font-size: var(--text-sm);
  color: var(--color-neutral-500);
}

.form-footer {
  text-align: center;
  margin-top: var(--space-5);
  color: var(--color-neutral-500);
  font-size: var(--text-sm);
}

@media (max-width: 768px) {
  .login-wrapper {
    flex-direction: column;
  }

  .login-illustration {
    display: none;
  }

  .login-card {
    width: 100%;
    max-width: 420px;
  }
}
</style>