<template>
  <div class="register-container">
    <div class="register-wrapper">
      <div class="register-illustration">
        <div class="music-icon">
          <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M9 18V5L21 3V16" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="6" cy="18" r="3" stroke="currentColor" stroke-width="2"/>
            <circle cx="18" cy="16" r="3" stroke="currentColor" stroke-width="2"/>
          </svg>
        </div>
        <h1>加入我们</h1>
        <p>开启你的音乐探索之旅</p>
      </div>

      <el-card class="register-card" shadow="never">
        <template #header>
          <div class="card-header">
            <h2>创建账号</h2>
            <p>注册以开始使用</p>
          </div>
        </template>
        <el-form :model="registerForm" :rules="registerRules" ref="registerFormRef" label-width="0">
          <el-form-item prop="username">
            <el-input v-model="registerForm.username" placeholder="用户名" size="large" prefix-icon="User" />
          </el-form-item>
          <el-form-item prop="password">
            <el-input v-model="registerForm.password" type="password" placeholder="密码（至少6位）" size="large" prefix-icon="Lock" show-password />
          </el-form-item>
          <el-form-item prop="confirmPassword">
            <el-input v-model="registerForm.confirmPassword" type="password" placeholder="确认密码" size="large" prefix-icon="Lock" show-password />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="handleRegister" size="large" style="width: 100%">注册</el-button>
          </el-form-item>
          <div class="form-footer">
            <span>已有账号？</span>
            <el-button text type="primary" @click="$router.push('/login')">立即登录</el-button>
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
const registerFormRef = ref(null)

const registerForm = reactive({
  username: '',
  password: '',
  confirmPassword: ''
})

const registerRules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码长度至少6位', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请确认密码', trigger: 'blur' },
    {
      validator: (rule, value, callback) => {
        if (value !== registerForm.password) {
          callback(new Error('两次输入的密码不一致'))
        } else {
          callback()
        }
      },
      trigger: 'blur'
    }
  ]
}

const handleRegister = async () => {
  if (!registerFormRef.value) return

  await registerFormRef.value.validate(async (valid) => {
    if (valid) {
      try {
        const response = await axios.post('/api/register/', {
          username: registerForm.username,
          password: registerForm.password
        })

        ElMessage.success('注册成功，请登录')
        router.push('/login')
      } catch (error) {
        console.error('注册错误:', error.response?.data)
        if (error.response?.data?.username) {
          ElMessage.error(error.response.data.username[0] || '用户名已存在')
        } else {
          ElMessage.error(error.response?.data?.error || '注册失败，请重试')
        }
      }
    }
  })
}
</script>

<style scoped>
.register-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background:
    radial-gradient(circle at 20% 50%, rgba(64, 158, 255, 0.1) 0%, transparent 50%),
    radial-gradient(circle at 80% 80%, rgba(103, 194, 58, 0.1) 0%, transparent 50%),
    var(--color-neutral-50);
  position: relative;
  overflow: hidden;
}

.register-container::before {
  content: '';
  position: absolute;
  top: -50%;
  right: -10%;
  width: 500px;
  height: 500px;
  background: var(--color-secondary);
  opacity: 0.05;
  border-radius: 50%;
}

.register-container::after {
  content: '';
  position: absolute;
  bottom: -30%;
  left: -5%;
  width: 400px;
  height: 400px;
  background: var(--color-primary);
  opacity: 0.05;
  border-radius: 50%;
}

.register-wrapper {
  display: flex;
  gap: var(--space-16);
  align-items: center;
  max-width: 1000px;
  width: 100%;
  padding: var(--space-8);
  position: relative;
  z-index: 1;
}

.register-illustration {
  flex: 1;
  text-align: center;
  color: var(--color-neutral-900);
}

.music-icon {
  width: 120px;
  height: 120px;
  margin: 0 auto var(--space-8);
  background: linear-gradient(135deg, var(--color-secondary) 0%, #85d257 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 20px 60px rgba(103, 194, 58, 0.3);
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

.register-illustration h1 {
  font-size: var(--text-2xl);
  font-weight: 600;
  margin-bottom: var(--space-4);
  color: var(--color-neutral-900);
}

.register-illustration p {
  font-size: var(--text-lg);
  color: var(--color-neutral-600);
}

.register-card {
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
  .register-wrapper {
    flex-direction: column;
  }

  .register-illustration {
    display: none;
  }

  .register-card {
    width: 100%;
    max-width: 420px;
  }
}
</style>