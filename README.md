# AI驱动的音乐推荐系统

一个基于 Django + Vue.js 的智能音乐推荐平台，使用协同过滤算法为用户提供个性化音乐推荐。

## 技术栈

### 后端
- **Django 5.1.4** - Web 框架
- **Django REST Framework** - RESTful API
- **SQLite** - 数据库
- **NumPy & Pandas** - 数据处理
- **Scikit-learn** - 机器学习算法

### 前端
- **Vue 3** - 前端框架
- **Element Plus** - UI 组件库
- **Vue Router** - 路由管理
- **Axios** - HTTP 客户端
- **Vite** - 构建工具

## 核心功能

### 用户功能
- ✅ 用户注册/登录
- ✅ 个人中心管理
- ✅ 查看评分历史
- ✅ 查看推荐历史

### 音乐功能
- ✅ 浏览歌曲列表
- ✅ 按类型筛选
- ✅ 搜索歌曲/歌手
- ✅ 查看歌曲详情
- ✅ 歌曲评分
- ✅ 评论功能

### 推荐功能
- ✅ 基于协同过滤的个性化推荐
- ✅ 相似歌曲推荐
- ✅ 热门歌曲排行榜
- ✅ 类型探索

## 项目结构

```
.
├── api/                          # Django 后端
│   ├── models.py                 # 数据模型
│   ├── views.py                  # API 视图
│   ├── serializers.py            # 序列化器
│   ├── urls.py                   # 路由配置
│   └── recommend.py              # 推荐算法
├── src/                          # Vue 前端
│   ├── views/                    # 页面组件
│   │   ├── HomeView.vue          # 首页
│   │   ├── LoginView.vue         # 登录页
│   │   ├── RegisterView.vue      # 注册页
│   │   ├── SongDetailView.vue    # 歌曲详情
│   │   ├── ProfileView.vue       # 个人中心
│   │   ├── DiscoverView.vue      # 发现音乐
│   │   └── RankingView.vue       # 排行榜
│   ├── router/                   # 路由配置
│   ├── styles/                   # 样式文件
│   │   └── design-tokens.css     # 设计系统变量
│   ├── App.vue                   # 根组件
│   └── main.js                   # 入口文件
├── DESIGN_SYSTEM.md              # 设计规范文档
└── db.sqlite3                    # SQLite 数据库
```

## 安装与运行

### 后端启动

1. 创建虚拟环境并安装依赖：
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install django djangorestframework numpy pandas scikit-learn
```

2. 运行数据库迁移：
```bash
python manage.py migrate
```

3. 初始化测试数据（可选）：
```bash
python init_data.py
```

4. 启动开发服务器：
```bash
python manage.py runserver
```

后端将运行在 `http://localhost:8000`

### 前端启动

1. 安装依赖：
```bash
npm install
```

2. 启动开发服务器：
```bash
npm run dev
```

前端将运行在 `http://localhost:5173`

## API 接口

### 认证接口
- `POST /api/register/` - 用户注册
- `POST /api/login/` - 用户登录

### 歌曲接口
- `GET /api/songs/` - 获取歌曲列表（支持分页、筛选、搜索）
- `GET /api/songs/{id}/` - 获取歌曲详情
- `GET /api/songs/popular/` - 获取热门歌曲

### 评分接口
- `GET /api/ratings/` - 获取评分列表
- `POST /api/ratings/` - 创建评分
- `PUT /api/ratings/{id}/` - 更新评分
- `GET /api/my-ratings/` - 获取我的评分

### 推荐接口
- `GET /api/recommendations/` - 获取个性化推荐
- `GET /api/recommendations/personalized/` - 获取个性化推荐（高级）
- `GET /api/recommendations/similar/?song_id={id}` - 获取相似歌曲

## 设计规范

项目遵循严格的设计系统规范，详见 [DESIGN_SYSTEM.md](./DESIGN_SYSTEM.md)

### 核心原则
- 使用 CSS 变量统一管理颜色、字体、间距
- 4px 基准网格系统
- 禁止使用蓝紫渐变背景
- 禁止使用魔法数字
- 所有样式使用设计 token

### 配色
- 主色：`#409EFF` (蓝色)
- 背景：`#f8f9fa` / `#ffffff`
- 文字：`#111827` / `#6b7280` / `#9ca3af`

## 推荐算法

系统使用基于用户的协同过滤算法：

1. **用户相似度计算**：使用余弦相似度计算用户之间的相似性
2. **评分预测**：基于相似用户的评分预测目标用户对歌曲的喜好
3. **推荐生成**：返回预测评分最高的歌曲

## 开发计划

### 已完成
- ✅ 用户认证系统
- ✅ 歌曲浏览与搜索
- ✅ 评分与评论功能
- ✅ 基础推荐算法
- ✅ 响应式设计
- ✅ 设计系统规范

### 待优化
- ⏳ 添加收藏功能前端界面
- ⏳ 播放历史记录
- ⏳ 更高级的推荐算法（矩阵分解、深度学习）
- ⏳ 实时音乐播放
- ⏳ 社交功能（关注、分享）
- ⏳ 数据可视化（用户画像、推荐解释）

## 许可证

MIT License
