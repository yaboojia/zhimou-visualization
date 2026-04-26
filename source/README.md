# 智眸 - 电商销售数据可视化分析系统

基于 Python Flask + ECharts 的电商销售数据可视化分析系统，是浙江经贸职业技术学院2026届软件技术专业毕业设计作品。

## 技术栈

| 层级 | 技术 |
|------|------|
| 后端框架 | Python 3.8+ / Flask 3.x |
| ORM | SQLAlchemy 2.x |
| 数据库 | SQLite（开发）/ MySQL 8.0（生产） |
| 前端可视化 | ECharts 5.5（CDN） |
| 地图数据 | 阿里云 DataV GeoJSON API |
| 跨域处理 | Flask-CORS |

## 快速开始

### 1. 环境要求

- Python 3.8 或更高版本
- pip 包管理器

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 生成模拟数据

```bash
python data/generate_data.py
```

生成的数据规模：
- 100 个用户 / 20 个商品 / 5 个品类 / 15 个区域
- 2,000 笔订单 / 3,421 条销售记录
- 时间范围：2024年1月 - 2025年12月

### 4. 启动系统

```bash
python run.py
```

### 5. 访问系统

浏览器打开 **http://localhost:5000**

## 项目结构

```
source/
├── run.py                        # 应用启动入口
├── config.py                     # 配置文件（数据库/端口/密钥）
├── requirements.txt              # Python 依赖清单
├── start.sh                      # 一键启动脚本
├── app/                          # Flask 应用
│   ├── __init__.py               # 应用工厂函数
│   ├── models.py                 # 6张表的 SQLAlchemy 模型
│   ├── database.py               # 数据库初始化 + CSV 自动导入
│   ├── api/                      # RESTful API 蓝图
│   │   ├── sales.py              # 销售仪表盘 API
│   │   ├── products.py           # 商品分析 API
│   │   ├── region.py             # 区域分析 API
│   │   └── users.py              # 用户分析 API
│   ├── services/                 # 业务逻辑层
│   │   ├── analysis.py           # 数据分析服务（20+ 统计查询）
│   │   └── collector.py          # 数据采集与验证服务
│   ├── templates/                # Jinja2 前端页面
│   │   ├── base.html             # 基础布局（导航栏+页脚）
│   │   ├── index.html            # 销售仪表盘
│   │   ├── products.html         # 商品分析
│   │   ├── region.html           # 区域分析（中国地图）
│   │   ├── users.html            # 用户行为分析
│   │   └── report.html           # 数据报表与导出
│   └── static/                   # 静态资源
│       ├── css/style.css         # 全局样式
│       └── js/charts.js          # ECharts 图表渲染辅助函数
└── data/                         # 数据目录
    ├── generate_data.py          # 模拟数据生成脚本
    └── sample/                   # 生成的 CSV 数据文件（运行后产生）
```

## 系统页面

### 1. 销售仪表盘

`GET /`

KPI 指标卡片 + 近30天销售趋势折线图 + 品类销售占比环形图。

### 2. 商品分析

`GET /products`

商品销售额排行榜 TOP20 + 品类销售占比 + 选中商品查看12个月趋势。

### 3. 区域分析

`GET /region`

全国各省热力地图（可缩放/平移） + 省份销售额/订单量排行柱状图。

### 4. 用户行为分析

`GET /users`

购买频次分布直方图 + RFM 用户价值分层散点图 + 新老用户占比 + 月度复购率趋势。

### 5. 数据报表

`GET /report`

选择报表类型和时间范围，预览数据明细，支持导出为 CSV 文件。

## API 接口

### 销售 API (`/api/sales`)

| 端点 | 方法 | 参数 | 说明 |
|------|------|------|------|
| `/dashboard` | GET | - | 仪表盘 KPI + 趋势 + 品类数据 |
| `/trend` | GET | `granularity`, `months` | 时间趋势分析 |
| `/yoy` | GET | `months` | 同比增长率 |

### 商品 API (`/api/products`)

| 端点 | 方法 | 参数 | 说明 |
|------|------|------|------|
| `/rank` | GET | `top`, `category`, `start_date`, `end_date` | 商品销售排行榜 |
| `/trend/<id>` | GET | `months` | 单品月度销售趋势 |
| `/category_pie` | GET | - | 品类销售占比 |
| `/category_trend` | GET | `months` | 各品类销售趋势对比 |

### 区域 API (`/api/region`)

| 端点 | 方法 | 参数 | 说明 |
|------|------|------|------|
| `/distribution` | GET | - | 各省销售额分布 |

### 用户 API (`/api/users`)

| 端点 | 方法 | 参数 | 说明 |
|------|------|------|------|
| `/frequency` | GET | - | 用户购买频次分布 |
| `/rfm` | GET | - | RFM 用户价值分层 |
| `/type_ratio` | GET | - | 新老用户销售占比 |
| `/repurchase` | GET | `months` | 月度复购率 |

## 数据库配置

### 默认：SQLite（无需安装）

系统默认使用 SQLite，数据库文件自动创建在 `data/zhimou.db`。

### 切换到 MySQL

设置环境变量：

```bash
export DATABASE_URL=mysql+pymysql://admin:zhimou2026@localhost:3306/zhimou_shop?charset=utf8mb4
```

## 数据库表结构

| 表名 | 说明 | 记录数（模拟） |
|------|------|----------------|
| `category` | 商品分类 | 5 |
| `product` | 商品信息 | 20 |
| `user` | 用户信息 | 100 |
| `region` | 区域信息 | 15 |
| `orders` | 订单信息 | 2,000 |
| `sale_record` | 销售明细 | 3,421 |

## 常见问题

**Q: 启动报错 `ModuleNotFoundError: No module named 'flask'`**

A: 先运行 `pip install -r requirements.txt`

**Q: 数据为空、图表无数据**

A: 运行 `python data/generate_data.py` 生成数据，再启动 `python run.py`

**Q: 端口被占用**

A: 修改 `config.py` 中的 `PORT` 值，或在启动前设置 `export PORT=5001`

**Q: 地图不显示**

A: 系统通过 CDN 加载阿里云 DataV 地图数据，请确保网络畅通
