# 考研时间规划系统

帮助考研学生高效管理备考时间与学习进度。

## 技术栈

| 层级 | 技术 |
|------|------|
| 后端框架 | FastAPI (Python) |
| ORM | SQLAlchemy + PyMySQL |
| 认证 | JWT (python-jose + bcrypt) |
| 前端框架 | Vue 3 + Vite |
| UI 组件 | Element Plus |
| 图表 | ECharts + vue-echarts |
| 数据库 | MySQL |

## 功能

- 用户注册/登录（JWT 认证）
- 科目管理 —— 设定每门科目的目标学习时长
- 学习计划 —— 分阶段（基础/强化/冲刺）制定每日计划
- 每日打卡 —— 记录学习时长与笔记
- 仪表盘 —— 倒计时、各科进度统计、每日学习时长趋势图
- 考研时间线 —— 报名/确认/考试/出分等关键节点

## 项目结构

```
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI 入口
│   │   ├── config.py         # 配置（数据库、JWT）
│   │   ├── database.py       # 数据库连接
│   │   ├── models.py         # SQLAlchemy 模型
│   │   ├── schemas.py        # Pydantic 数据校验
│   │   ├── auth.py           # JWT 认证
│   │   ├── seed.py           # 数据库初始化
│   │   └── routers/          # API 路由
│   │       ├── users.py      # 用户相关
│   │       ├── subjects.py   # 科目管理
│   │       ├── plans.py      # 学习计划
│   │       ├── checkins.py   # 打卡记录
│   │       └── dashboard.py  # 仪表盘统计
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── views/            # 页面组件
│   │   │   ├── Login.vue
│   │   │   ├── Register.vue
│   │   │   ├── Dashboard.vue
│   │   │   ├── Subjects.vue
│   │   │   ├── Plans.vue
│   │   │   ├── CheckIn.vue
│   │   │   └── Profile.vue
│   │   ├── components/       # 布局组件
│   │   ├── router/           # 路由配置
│   │   └── api/              # API 请求封装
│   ├── package.json
│   └── vite.config.js
├── test-frontend.py          # 前端截图测试
└── test-screenshots/         # 测试截图
```

## 快速开始

### 环境要求

- Python 3.10+
- Node.js 18+
- MySQL 8.0+

### 后端

```bash
cd backend

# 创建虚拟环境
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量（可选，默认连接本地 MySQL）
# DATABASE_URL=mysql+pymysql://root:密码@localhost:3306/kaoyan
# SECRET_KEY=你的密钥

# 确保 MySQL 中已创建 kaoyan 数据库，然后启动
uvicorn app.main:app --reload --port 8000
```

API 文档自动生成：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 前端

```bash
cd frontend

npm install
npm run dev
```

访问 http://localhost:5173

## API 概览

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/register` | 注册 |
| POST | `/api/login` | 登录 |
| GET | `/api/users/me` | 获取当前用户 |
| PUT | `/api/users/me` | 更新个人信息 |
| GET/POST | `/api/subjects` | 科目列表/创建 |
| PUT/DELETE | `/api/subjects/{id}` | 更新/删除科目 |
| GET/POST | `/api/plans` | 计划列表/创建 |
| PUT/DELETE | `/api/plans/{id}` | 更新/删除计划 |
| GET/POST | `/api/checkins` | 打卡记录/创建 |
| GET | `/api/dashboard/stats` | 学习统计 |
| GET | `/api/dashboard/countdown` | 考研倒计时 |
| GET | `/api/timeline` | 考研时间线 |
