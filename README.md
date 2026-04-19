# 广东互联网产业招聘平台

## 项目简介

基于149万+真实招聘数据构建的Web版广东互联网产业招聘网站，提供智能筛选、数据可视化等功能。

## 技术架构

- **后端**：Python Flask + Pandas
- **前端**：HTML5 + CSS3 + JavaScript (原生)
- **可视化**：Chart.js
- **设计模式**：前后端分离（RESTful API）

## 核心功能

### 1. 多条件组合筛选
- 工作城市
- 经验要求
- 学历要求
- 行业领域
- 关键词搜索
- 薪资范围

### 2. 职位展示
- 完整职位信息卡片
- 薪资范围高亮显示
- 企业信息展示
- 技能标签云

### 3. 分页功能
- 每页20条记录
- 智能页码导航
- 总数统计

### 4. 数据可视化
- 城市分布TOP10
- 学历分布饼图
- 热门岗位排行
- 行业分布图

### 5. 响应式设计
- 支持PC、平板、手机
- 自适应布局

## 安装与运行

### 环境要求
- Python 3.8+
- pip包管理器

### 安装依赖
```bash
cd 招聘网站
pip install -r requirements.txt
```

### 启动服务
```bash
python app.py
```

### 访问网站
打开浏览器访问：http://localhost:5000

## API接口文档

### 初始化接口
```
GET /api/init
返回：筛选选项列表和基本信息
```

### 职位查询接口
```
GET /api/jobs?page=1&per_page=20&city=深圳&education=本科
参数：
- page: 页码
- per_page: 每页数量
- city: 城市
- experience: 经验要求
- education: 学历要求
- business: 行业
- keyword: 关键词
- salary_min: 最低薪资
- salary_max: 最高薪资
返回：职位列表和分页信息
```

### 统计数据接口
```
GET /api/statistics
返回：各类统计数据用于可视化
```

### 职位详情接口
```
GET /api/job/<job_id>
返回：单个职位详细信息
```

## 数据来源

广东省互联网产业高质量数据集（149万+条记录）
