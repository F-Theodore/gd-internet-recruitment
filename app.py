"""
广东互联网产业招聘网站 - 后端API
基于Flask框架，提供数据查询、筛选、分页等接口
"""

from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import pandas as pd
import numpy as np
import os

app = Flask(__name__)
CORS(app)

# 全局变量存储数据
df = None
DATA_FILE = 'D:\\Desktop\\数据集比赛\\合集\\广东省互联网产业高质量数据集_清洗后.csv'

def load_data():
    """加载数据集"""
    global df
    if df is None:
        if os.path.exists(DATA_FILE):
            print(f"正在加载数据文件：{DATA_FILE}")
            df = pd.read_csv(DATA_FILE, encoding='utf-8')
            print(f"数据加载成功！共 {len(df)} 条记录")
            return True
        else:
            print(f"数据文件不存在：{DATA_FILE}")
            return False
    return True


@app.route('/')
def index():
    """主页 - 返回前端页面"""
    return render_template('index.html')


@app.route('/api/init', methods=['GET'])
def init_data():
    """初始化数据并返回基本信息"""
    success = load_data()
    if not success:
        return jsonify({'error': '数据文件不存在'}), 404
    
    # 获取筛选选项
    options = {
        'cities': sorted(df['city'].dropna().unique().tolist()),
        'experiences': sorted(df['experience'].dropna().unique().tolist()),
        'educations': sorted(df['education'].dropna().unique().tolist()),
        'businesses': sorted(df['business'].dropna().unique().tolist())[:50],  # 限制数量
        'total_records': len(df),
        'salary_range': {
            'min': float(df['starting_salary'].min()),
            'max': float(df['salary'].max())
        }
    }
    
    return jsonify(options)


@app.route('/api/jobs', methods=['GET'])
def get_jobs():
    """获取职位列表（支持分页和筛选）"""
    if not load_data():
        return jsonify({'error': '数据未加载'}), 500
    
    # 获取筛选参数
    city = request.args.get('city', '')
    experience = request.args.get('experience', '')
    education = request.args.get('education', '')
    business = request.args.get('business', '')
    keyword = request.args.get('keyword', '')
    salary_min = request.args.get('salary_min', type=float)
    salary_max = request.args.get('salary_max', type=float)
    
    # 获取分页参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    # 筛选数据
    filtered_df = df.copy()
    
    if city:
        filtered_df = filtered_df[filtered_df['city'] == city]
    if experience:
        filtered_df = filtered_df[filtered_df['experience'] == experience]
    if education:
        filtered_df = filtered_df[filtered_df['education'] == education]
    if business:
        filtered_df = filtered_df[filtered_df['business'] == business]
    if keyword:
        mask = (filtered_df['name'].str.contains(keyword, case=False, na=False) |
                filtered_df['company'].str.contains(keyword, case=False, na=False) |
                filtered_df['keyword'].str.contains(keyword, case=False, na=False))
        filtered_df = filtered_df[mask]
    if salary_min is not None:
        filtered_df = filtered_df[filtered_df['starting_salary'] >= salary_min]
    if salary_max is not None:
        filtered_df = filtered_df[filtered_df['salary'] <= salary_max]
    
    # 计算分页
    total = len(filtered_df)
    total_pages = (total + per_page - 1) // per_page
    start = (page - 1) * per_page
    end = start + per_page
    
    # 获取当前页数据
    page_data = filtered_df.iloc[start:end].to_dict('records')
    
    return jsonify({
        'jobs': page_data,
        'pagination': {
            'current_page': page,
            'per_page': per_page,
            'total': total,
            'total_pages': total_pages,
            'has_next': page < total_pages,
            'has_prev': page > 1
        }
    })


@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """获取统计数据用于可视化"""
    if not load_data():
        return jsonify({'error': '数据未加载'}), 500
    
    stats = {
        'city_distribution': df['city'].value_counts().head(10).to_dict(),
        'salary_distribution': {
            'avg': round(float(df['salary'].mean()), 2),
            'median': round(float(df['salary'].median()), 2),
            'min': float(df['starting_salary'].min()),
            'max': float(df['salary'].max())
        },
        'education_distribution': df['education'].value_counts().to_dict(),
        'experience_distribution': df['experience'].value_counts().to_dict(),
        'top_companies': df['company'].value_counts().head(10).to_dict(),
        'top_jobs': df['name'].value_counts().head(10).to_dict(),
        'total_records': len(df),
        'business_distribution': df['business'].value_counts().head(15).to_dict()
    }
    
    return jsonify(stats)


@app.route('/api/job/<job_id>', methods=['GET'])
def get_job_detail(job_id):
    """获取单个职位详情"""
    if not load_data():
        return jsonify({'error': '数据未加载'}), 500
    
    job = df[df['id'] == job_id]
    if job.empty:
        return jsonify({'error': '职位不存在'}), 404
    
    return jsonify(job.iloc[0].to_dict())


if __name__ == '__main__':
    print("=" * 60)
    print("广东互联网产业招聘网站 - 后端服务")
    print("=" * 60)
    app.run(debug=True, port=5000, host='0.0.0.0')
