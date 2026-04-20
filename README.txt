# AI驱动的音乐推荐系统

## 项目简介

这是一个基于Vue 3 + Django + 协同过滤算法的AI驱动音乐推荐系统。系统使用AI编程工具开发，无需手写代码即可完成全栈项目。

## 技术栈

### 前端
- Vue 3
- Element Plus
- Vite
- vue-router
- Axios

### 后端
- Django 4.x
- Django REST Framework
- SQLite
- Token认证

### 推荐算法
- 基于用户的协同过滤算法（使用余弦相似度）

### 数据处理
- NumPy
- Pandas

## 项目结构

```
Al驱动的音乐推荐系统/
├── api/                 # 后端API应用
│   ├── migrations/      # 数据库迁移文件
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py        # 数据模型
│   ├── recommend.py     # 推荐算法实现
│   ├── serializers.py   # 序列化器
│   ├── tests.py
│   ├── urls.py          # API路由
│   └── views.py         # API视图
├── music_recommendation_system/  # Django项目配置
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py      # 项目配置
│   ├── urls.py          # 项目路由
│   └── wsgi.py
├── src/                 # 前端源代码
│   ├── router/          # 前端路由
│   ├── styles/          # 样式文件
│   ├── views/           # 前端页面
│   ├── App.vue          # 根组件
│   └── main.js          # 入口文件
├── .gitignore           # Git忽略文件
├── DESIGN_SYSTEM.md     # 设计系统文档
├── README.md            # 项目说明
├── README.txt           # 项目说明（纯文本版）
├── db.sqlite3           # SQLite数据库文件
├── init_data.py         # 初始化测试数据
├── manage.py            # Django管理脚本
├── package-lock.json    # npm依赖锁文件
└── package.json         # npm项目配置
```

## 功能特性

1. **用户认证**：注册、登录、退出功能
2. **歌曲管理**：浏览全部歌曲、按类型筛选、搜索歌曲
3. **评分系统**：为歌曲评分、查看评分历史
4. **推荐系统**：基于用户协同过滤的个性化推荐
5. **排行榜**：热门歌曲排行榜
6. **发现音乐**：按类型浏览音乐
7. **个人中心**：查看个人信息、评分历史、推荐历史

## 快速开始

### 环境要求
- Python 3.10+
- Node.js 18+

### 安装步骤

1. **克隆项目**
   ```bash
   git clone <repository-url>
   cd Al驱动的音乐推荐系统
   ```

2. **安装后端依赖**
   ```bash
   pip install django djangorestframework djangorestframework-simplejwt django-cors-headers numpy pandas
   ```

3. **安装前端依赖**
   ```bash
   npm install
   ```

4. **初始化数据库**
   ```bash
   python manage.py migrate
   python init_data.py
   ```

5. **启动后端服务器**
   ```bash
   python manage.py runserver
   ```

6. **启动前端服务器**
   ```bash
   npm run dev
   ```

### 测试账号

系统初始化时创建了以下测试账号：

- 用户名：user1，密码：password123
- 用户名：user2，密码：password123
- 用户名：user3，密码：password123

这些用户都有完整的评分记录，可以直接登录体验推荐功能。

## 核心功能实现

### 推荐算法

推荐算法基于用户的协同过滤，使用余弦相似度计算用户之间的相似度，然后基于相似用户的评分来预测目标用户对未评分歌曲的喜好程度。

### API接口

- **用户认证**：/api/register/、/api/login/
- **歌曲管理**：/api/songs/、/api/songs/popular/
- **评分管理**：/api/ratings/、/api/my-ratings/
- **推荐系统**：/api/recommendations/

### 前端页面

- **首页**：推荐歌曲、全部歌曲列表
- **发现音乐**：按类型浏览音乐
- **排行榜**：热门歌曲排行榜
- **歌曲详情**：歌曲详情、评分功能
- **个人中心**：个人信息、评分历史、推荐历史
- **登录/注册**：用户认证

## 项目亮点

1. **全栈AI开发**：使用AI编程工具完成全栈项目开发，无需手写代码
2. **个性化推荐**：基于协同过滤算法的个性化音乐推荐
3. **响应式设计**：适配不同屏幕尺寸的响应式界面
4. **良好的用户体验**：流畅的动画效果、清晰的视觉层次
5. **完整的功能**：从用户认证到推荐系统的完整功能实现

## 部署说明

### 生产环境部署

1. **前端构建**
   ```bash
   npm run build
   ```

2. **后端部署**
   - 使用Gunicorn作为WSGI服务器
   - 配置Nginx作为反向代理
   - 配置数据库（推荐使用PostgreSQL）

3. **环境变量配置**
   - 配置SECRET_KEY
   - 配置数据库连接信息
   - 配置CORS允许的源

## 许可证

本项目采用MIT许可证。

## 联系方式

如有问题或建议，请联系项目维护者。
