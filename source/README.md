# 智眸 - 电商销售数据可视化分析系统

基于Python Flask + ECharts的电商销售数据可视化分析系统。

## 技术栈

- **后端**: Python 3.8+ / Flask 3.0 / SQLAlchemy 2.0
- **前端**: HTML5 / CSS3 / JavaScript / ECharts 5.5
- **数据库**: SQLite (开发) / MySQL 8.0 (生产)

## 快速启动

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 生成模拟数据

```bash
python data/generate_data.py
```

### 3. 启动应用

```bash
python run.py
```

### 4. 访问系统

打开浏览器访问 http://localhost:5000

## 项目结构

```
source/
├── run.py                  # 启动入口
├── config.py               # 配置文件
├── requirements.txt        # Python依赖
├── app/                    # Flask应用
│   ├── __init__.py         # 应用工厂
│   ├── models.py           # 数据模型(ORM)
│   ├── database.py         # 数据库初始化与自动导入
│   ├── api/                # REST API 蓝图
│   │   ├── sales.py        # 销售总览API
│   │   ├── products.py     # 商品分析API
│   │   ├── region.py       # 区域分析API
│   │   └── users.py        # 用户分析API
│   ├── services/           # 业务逻辑层
│   │   ├── analysis.py     # 数据分析服务
│   │   └── collector.py    # 数据采集服务
│   ├── templates/          # Jinja2 模板
│   │   ├── base.html       # 基础模板
│   │   ├── index.html      # 销售仪表盘
│   │   ├── products.html   # 商品分析
│   │   ├── region.html     # 区域分析
│   │   ├── users.html      # 用户分析
│   │   └── report.html     # 数据报表
│   └── static/             # 静态资源
│       ├── css/style.css
│       └── js/charts.js
├── data/                   # 数据文件
│   ├── generate_data.py    # 模拟数据生成脚本
│   └── sample/             # 生成的CSV数据文件
└── README.md
```

## API 接口

| 端点 | 方法 | 说明 |
|------|------|------|
| /api/sales/dashboard | GET | 销售仪表盘KPI+趋势 |
| /api/sales/trend | GET | 时间趋势分析 |
| /api/sales/yoy | GET | 同比增长率 |
| /api/products/rank | GET | 商品销售排行 |
| /api/products/trend/<id> | GET | 单品销售趋势 |
| /api/products/category_pie | GET | 品类销售占比 |
| /api/region/distribution | GET | 区域销售分布 |
| /api/users/frequency | GET | 用户购买频次 |
| /api/users/rfm | GET | RFM用户分层 |
| /api/users/type_ratio | GET | 新老用户占比 |
| /api/users/repurchase | GET | 月度复购率 |

## 数据库配置

默认使用 SQLite（免安装）。切换到 MySQL：

```bash
export DATABASE_URL=mysql+pymysql://admin:zhimou2026@localhost:3306/zhimou_shop
```

## 模拟数据说明

- 100个用户、20个商品、5个品类、15个区域
- 2000笔订单、约5000条销售记录
- 时间范围：2024年1月 - 2025年12月
