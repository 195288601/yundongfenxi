#!/usr/bin/env python3
"""
生成示例运动数据的脚本
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_sample_data():
    """生成示例运动数据"""
    np.random.seed(42)
    
    # 生成时间序列 - 减少数据量但增加运动员多样性
    start_date = datetime(2024, 1, 1)
    dates = [start_date + timedelta(minutes=i) for i in range(500)]
    
    # 运动员列表 - 增加更多运动员
    athletes = ['A001', 'A002', 'A003', 'A004', 'A005', 'A006', 'A007', 'A008']
    
    # 为每个运动员设置不同的特征
    athlete_profiles = {
        'A001': {'base_speed': 18, 'base_hr': 160, 'skill_level': 'elite'},
        'A002': {'base_speed': 15, 'base_hr': 150, 'skill_level': 'advanced'},
        'A003': {'base_speed': 12, 'base_hr': 140, 'skill_level': 'intermediate'},
        'A004': {'base_speed': 20, 'base_hr': 170, 'skill_level': 'elite'},
        'A005': {'base_speed': 14, 'base_hr': 145, 'skill_level': 'intermediate'},
        'A006': {'base_speed': 16, 'base_hr': 155, 'skill_level': 'advanced'},
        'A007': {'base_speed': 13, 'base_hr': 142, 'skill_level': 'beginner'},
        'A008': {'base_speed': 19, 'base_hr': 165, 'skill_level': 'elite'}
    }
    
    data = []
    for i, timestamp in enumerate(dates):
        # 确保每个运动员都有数据
        athlete_id = athletes[i % len(athletes)]
        profile = athlete_profiles[athlete_id]
        
        # 基于运动员特征生成数据
        base_speed = profile['base_speed']
        base_hr = profile['base_hr']
        
        # 模拟运动数据 - 添加个人特征和随机变化
        speed_variation = np.sin(i/30) * 3 + np.random.normal(0, 2)
        speed = max(5, base_speed + speed_variation)
        
        # 心率与速度和个人基础心率相关
        hr_variation = (speed - base_speed) * 2 + np.random.normal(0, 10)
        heart_rate = max(80, min(200, base_hr + hr_variation))
        
        # 模拟运动轨迹 - 不同运动员有不同的运动模式
        athlete_offset = hash(athlete_id) % 100
        x_pos = 50 + athlete_offset/10 + np.sin(i/50) * 15 + np.random.normal(0, 5)
        y_pos = 50 + athlete_offset/20 + np.cos(i/50) * 15 + np.random.normal(0, 5)
        
        # 功率与速度和运动员水平相关
        skill_multiplier = {'beginner': 0.8, 'intermediate': 1.0, 'advanced': 1.2, 'elite': 1.4}
        power_base = speed * 8 * skill_multiplier[profile['skill_level']]
        power = max(50, power_base + np.random.normal(0, 25))
        
        data.append({
            'timestamp': timestamp,
            'athlete_id': athlete_id,
            'speed': round(speed, 2),
            'heart_rate': int(heart_rate),
            'x_position': round(x_pos, 2),
            'y_position': round(y_pos, 2),
            'power': round(power, 1)
        })
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    # 确保目录存在
    os.makedirs("sample_data", exist_ok=True)
    
    # 生成示例数据
    df = generate_sample_data()
    
    # 保存为CSV文件
    output_file = "sample_data/sports_sample_data.csv"
    df.to_csv(output_file, index=False)
    
    print(f"✅ 示例数据已生成：{output_file}")
    print(f"📊 数据行数：{len(df)}")
    print(f"👥 运动员数量：{df['athlete_id'].nunique()}")
    print(f"📅 时间范围：{df['timestamp'].min()} 到 {df['timestamp'].max()}")
    
    # 显示每个运动员的数据量
    print("\n👥 各运动员数据分布：")
    athlete_counts = df['athlete_id'].value_counts().sort_index()
    for athlete, count in athlete_counts.items():
        print(f"  {athlete}: {count} 条记录")
    
    # 显示数据预览
    print("\n📋 数据预览：")
    print(df.head(10))
    
    # 基础统计
    print("\n📈 基础统计：")
    numeric_cols = ['speed', 'heart_rate', 'power', 'x_position', 'y_position']
    print(df[numeric_cols].describe())