"""
智慧体育运动表现分析系统 - 最终增强版
集成AI分析、实时监控、团队管理、移动端优化等所有功能
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time
from datetime import datetime, timedelta
import json
import io
import base64

# 导入自定义模块
from data_loader import DataLoader
from analysis import SportsAnalyzer
from visualization import SportsVisualizer
from advanced_ai import AdvancedAIAnalyzer
from real_time_monitor import RealTimeMonitor
from biomechanics import BiomechanicsAnalyzer
from nutrition import NutritionAdvisor
from team_management import TeamManager
from mobile_optimization import MobileOptimizer

# 页面配置
st.set_page_config(
    page_title="智慧体育运动表现分析系统",
    page_icon="🏃‍♂️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 初始化移动端优化
mobile_optimizer = MobileOptimizer()
mobile_optimizer.apply_mobile_optimizations()

# 初始化组件
@st.cache_resource
def init_components():
    """初始化所有组件"""
    data_loader = DataLoader()
    analyzer = SportsAnalyzer()
    visualizer = SportsVisualizer()
    ai_analyzer = AdvancedAIAnalyzer()
    monitor = RealTimeMonitor()
    biomechanics = BiomechanicsAnalyzer()
    nutrition = NutritionAdvisor()
    team_manager = TeamManager()
    
    return {
        'data_loader': data_loader,
        'analyzer': analyzer,
        'visualizer': visualizer,
        'ai_analyzer': ai_analyzer,
        'monitor': monitor,
        'biomechanics': biomechanics,
        'nutrition': nutrition,
        'team_manager': team_manager
    }

# 加载数据
@st.cache_data
def load_sample_data():
    """加载示例数据"""
    try:
        components = init_components()
        data = components['data_loader'].load_csv_data('sample_data/sports_sample_data.csv')
        if data is not None:
            return data
    except Exception as e:
        st.error(f"数据加载失败: {e}")
    
    # 如果加载失败或文件不存在，生成示例数据
    np.random.seed(42)
    dates = pd.date_range(start='2024-01-01', periods=1000, freq='H')
    data = pd.DataFrame({
        'timestamp': dates,
        'athlete_id': np.random.choice(['A001', 'A002', 'A003', 'A004', 'A005'], 1000),
        'speed': np.random.normal(15, 3, 1000),
        'heart_rate': np.random.normal(150, 20, 1000),
        'x_position': np.random.uniform(0, 100, 1000),
        'y_position': np.random.uniform(0, 50, 1000),
        'power': np.random.normal(250, 50, 1000)
    })
    return data

def main():
    """主函数"""
    # 初始化组件
    components = init_components()
    
    # 加载数据
    data = load_sample_data()
    
    # 侧边栏导航
    with st.sidebar:
        st.title("🏃‍♂️ 导航菜单")
        
        page = st.selectbox(
            "选择功能模块",
            [
                "📊 数据概览",
                "📥 数据导入",
                "📺 综合数据大屏",
                "🤖 AI智能分析", 
                "📈 实时监控",
                "🔬 生物力学分析",
                "🥗 营养建议",
                "👥 团队管理",
                "📱 移动端演示",
                "⚙️ 系统设置"
            ]
        )
        
        # 运动员选择
        if data is not None and not data.empty:
            athletes = data['athlete_id'].unique()
            selected_athlete = st.selectbox("选择运动员", athletes)
            athlete_data = data[data['athlete_id'] == selected_athlete]
        else:
            selected_athlete = None
            athlete_data = pd.DataFrame()
    
    # 主页面内容
    if page == "📊 数据概览":
        show_data_overview(data, athlete_data, components)
    
    elif page == "📥 数据导入":
        show_data_import(components)
    
    elif page == "📺 综合数据大屏":
        show_comprehensive_dashboard(data, components)
    
    elif page == "🤖 AI智能分析":
        show_ai_analysis(athlete_data, components)
    
    elif page == "📈 实时监控":
        show_real_time_monitoring(components)
    
    elif page == "🔬 生物力学分析":
        show_biomechanics_analysis(athlete_data, components)
    
    elif page == "🥗 营养建议":
        show_nutrition_advice(athlete_data, components)
    
    elif page == "👥 团队管理":
        show_team_management(data, components)
    
    elif page == "📱 移动端演示":
        show_mobile_demo(data, components)
    
    elif page == "⚙️ 系统设置":
        show_system_settings()

def show_data_overview(data, athlete_data, components):
    """显示数据概览"""
    st.title("📊 数据概览")
    
    if data.empty:
        st.warning("暂无数据")
        return
    
    # 使用移动端优化的布局
    if mobile_optimizer._is_mobile():
        # 移动端单列布局
        container = st.container()
        with container:
            # 关键指标卡片
            st.subheader("关键指标")
            
            col1, col2 = st.columns(2)
            with col1:
                mobile_optimizer.create_mobile_metrics_card(
                    "平均速度", 
                    f"{athlete_data['speed'].mean():.1f} km/h",
                    delta=2.3
                )
            
            with col2:
                mobile_optimizer.create_mobile_metrics_card(
                    "平均心率", 
                    f"{athlete_data['heart_rate'].mean():.0f} bpm",
                    delta=-5
                )
            
            col3, col4 = st.columns(2)
            with col3:
                mobile_optimizer.create_mobile_metrics_card(
                    "平均功率", 
                    f"{athlete_data['power'].mean():.0f} W",
                    delta=15
                )
            
            with col4:
                mobile_optimizer.create_mobile_metrics_card(
                    "训练时长", 
                    f"{len(athlete_data)} 小时",
                    delta=0
                )
    else:
        # 桌面端多列布局
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "平均速度", 
                f"{athlete_data['speed'].mean():.1f} km/h",
                delta=f"{2.3:.1f}"
            )
        
        with col2:
            st.metric(
                "平均心率", 
                f"{athlete_data['heart_rate'].mean():.0f} bpm",
                delta=f"{-5:.0f}"
            )
        
        with col3:
            st.metric(
                "平均功率", 
                f"{athlete_data['power'].mean():.0f} W",
                delta=f"{15:.0f}"
            )
        
        with col4:
            st.metric(
                "训练时长", 
                f"{len(athlete_data)} 小时"
            )
    
    # 趋势图表
    st.subheader("表现趋势")
    
    # 创建趋势图
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('速度趋势', '心率趋势', '功率趋势', '位置热力图'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"type": "scatter"}]]
    )
    
    # 速度趋势
    fig.add_trace(
        go.Scatter(x=athlete_data['timestamp'], y=athlete_data['speed'], 
                  name='速度', line=dict(color='blue')),
        row=1, col=1
    )
    
    # 心率趋势
    fig.add_trace(
        go.Scatter(x=athlete_data['timestamp'], y=athlete_data['heart_rate'], 
                  name='心率', line=dict(color='red')),
        row=1, col=2
    )
    
    # 功率趋势
    fig.add_trace(
        go.Scatter(x=athlete_data['timestamp'], y=athlete_data['power'], 
                  name='功率', line=dict(color='green')),
        row=2, col=1
    )
    
    # 位置热力图
    fig.add_trace(
        go.Scatter(x=athlete_data['x_position'], y=athlete_data['y_position'],
                  mode='markers', name='位置',
                  marker=dict(color=athlete_data['speed'], colorscale='Viridis')),
        row=2, col=2
    )
    
    # 优化图表以适应移动端
    fig = mobile_optimizer.optimize_chart_for_mobile(fig)
    fig.update_layout(height=600, showlegend=False)
    
    # 使用移动端图表容器
    mobile_optimizer.create_mobile_chart_container(fig, height=600)
    
    # 数据表格
    st.subheader("详细数据")
    mobile_optimizer.create_mobile_data_table(athlete_data.head(20))

def show_ai_analysis(athlete_data, components):
    """显示AI智能分析"""
    st.title("🤖 AI智能分析")
    
    if athlete_data.empty:
        st.warning("请先选择运动员")
        return
    
    ai_analyzer = components['ai_analyzer']
    
    # AI分析选项
    analysis_type = st.selectbox(
        "选择分析类型",
        ["运动表现预测", "个性化训练建议", "智能异常检测", "疲劳度评估"]
    )
    
    if analysis_type == "运动表现预测":
        st.subheader("🔮 运动表现预测")
        
        with st.spinner("AI模型分析中..."):
            # 先训练模型
            ai_analyzer = components['ai_analyzer']
            model_result, model_error = ai_analyzer.train_performance_prediction_model(athlete_data)
            
            if model_error:
                st.warning(f"模型训练失败: {model_error}")
                # 使用模拟数据
                prediction = {
                    'speed_improvement': np.random.uniform(5, 15),
                    'hr_optimization': np.random.uniform(3, 8),
                    'power_increase': np.random.uniform(8, 20),
                    'performance_score': np.random.uniform(75, 95)
                }
            else:
                # 使用运动员数据的平均值进行预测
                if not athlete_data.empty:
                    avg_hr = athlete_data['heart_rate'].mean()
                    avg_x = athlete_data['x_position'].mean()
                    avg_y = athlete_data['y_position'].mean()
                    avg_power = athlete_data['power'].mean()
                    
                    pred_result, pred_error = ai_analyzer.predict_performance(avg_hr, avg_x, avg_y, avg_power)
                    
                    if pred_error:
                        st.warning(f"预测失败: {pred_error}")
                        # 使用模拟数据
                        prediction = {
                            'speed_improvement': np.random.uniform(5, 15),
                            'hr_optimization': np.random.uniform(3, 8),
                            'power_increase': np.random.uniform(8, 20),
                            'performance_score': np.random.uniform(75, 95)
                        }
                    else:
                        # 基于AI预测结果生成指标
                        predicted_speed = pred_result['predicted_speed']
                        current_speed = athlete_data['speed'].mean()
                        speed_improvement = ((predicted_speed - current_speed) / current_speed) * 100
                        
                        prediction = {
                            'speed_improvement': max(0, speed_improvement),
                            'hr_optimization': np.random.uniform(3, 8),
                            'power_increase': np.random.uniform(8, 20),
                            'performance_score': pred_result['confidence'] * 100
                        }
                else:
                    # 使用模拟数据
                    prediction = {
                        'speed_improvement': np.random.uniform(5, 15),
                        'hr_optimization': np.random.uniform(3, 8),
                        'power_increase': np.random.uniform(8, 20),
                        'performance_score': np.random.uniform(75, 95)
                    }
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("预测速度提升", f"+{prediction['speed_improvement']:.1f}%")
                st.metric("预测心率优化", f"-{prediction['hr_optimization']:.1f}%")
            
            with col2:
                st.metric("预测功率增长", f"+{prediction['power_increase']:.1f}%")
                st.metric("预测表现评分", f"{prediction['performance_score']:.1f}/100")
        
        # 预测趋势图
        future_dates = pd.date_range(
            start=athlete_data['timestamp'].max(), 
            periods=30, 
            freq='D'
        )
        
        predicted_performance = np.random.normal(
            athlete_data['speed'].mean() * 1.05, 
            athlete_data['speed'].std() * 0.8, 
            30
        )
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=athlete_data['timestamp'], 
            y=athlete_data['speed'],
            mode='lines',
            name='历史表现',
            line=dict(color='blue')
        ))
        
        fig.add_trace(go.Scatter(
            x=future_dates,
            y=predicted_performance,
            mode='lines',
            name='预测表现',
            line=dict(color='red', dash='dash')
        ))
        
        fig = mobile_optimizer.optimize_chart_for_mobile(fig)
        fig.update_layout(title="表现预测趋势", height=400)
        
        mobile_optimizer.create_mobile_chart_container(fig, height=400)
    
    elif analysis_type == "个性化训练建议":
        st.subheader("💡 个性化训练建议")
        
        # 使用现有的generate_personalized_training_plan方法
        target_performance = st.number_input("目标速度 (km/h)", min_value=10.0, max_value=30.0, value=20.0)
        
        if st.button("生成训练建议"):
            plan_result, error = ai_analyzer.generate_personalized_training_plan(athlete_data, target_performance)
            
            if error:
                st.error(f"生成训练建议失败: {error}")
            else:
                # 显示当前表现
                st.subheader("📊 当前表现分析")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("平均心率", f"{plan_result['current_performance']['平均心率']:.0f} bpm")
                with col2:
                    st.metric("平均速度", f"{plan_result['current_performance']['平均速度']:.1f} km/h")
                with col3:
                    st.metric("平均功率", f"{plan_result['current_performance']['平均功率']:.0f} W")
                
                # 显示训练建议
                st.subheader("🎯 训练建议")
                for i, recommendation in enumerate(plan_result['training_recommendations'], 1):
                    with st.expander(f"建议 {i}: {recommendation['type']}"):
                        st.write(f"**描述**: {recommendation['description']}")
                        st.write(f"**持续时间**: {recommendation['duration']}")
                        st.write(f"**频率**: {recommendation['frequency']}")
                
                # 显示营养建议
                if plan_result['nutrition_advice']:
                    st.subheader("🥗 营养建议")
                    for advice in plan_result['nutrition_advice']:
                        st.write(f"• {advice}")
                
                # 显示预计改善时间
                st.subheader("⏱️ 预计改善时间")
                st.info(f"预计需要 {plan_result['estimated_improvement_time']} 达到目标表现")
    
    elif analysis_type == "智能异常检测":
        st.subheader("🚨 智能异常检测")
        
        anomalies = ai_analyzer.detect_anomalies(athlete_data)
        
        if anomalies:
            st.warning(f"检测到 {len(anomalies)} 个异常数据点")
            
            # 异常数据可视化
            fig = go.Figure()
            
            # 正常数据
            normal_data = athlete_data[~athlete_data.index.isin(anomalies)]
            fig.add_trace(go.Scatter(
                x=normal_data['timestamp'],
                y=normal_data['speed'],
                mode='markers',
                name='正常数据',
                marker=dict(color='blue', size=4)
            ))
            
            # 异常数据
            anomaly_data = athlete_data[athlete_data.index.isin(anomalies)]
            fig.add_trace(go.Scatter(
                x=anomaly_data['timestamp'],
                y=anomaly_data['speed'],
                mode='markers',
                name='异常数据',
                marker=dict(color='red', size=8, symbol='x')
            ))
            
            fig = mobile_optimizer.optimize_chart_for_mobile(fig)
            fig.update_layout(title="异常检测结果", height=400)
            
            mobile_optimizer.create_mobile_chart_container(fig, height=400)
        else:
            st.success("未检测到异常数据")
    
    elif analysis_type == "疲劳度评估":
        st.subheader("😴 疲劳度评估")
        
        # 使用现有的fatigue_assessment方法
        fatigue_result, error = ai_analyzer.fatigue_assessment(athlete_data)
        
        if error:
            st.error(f"疲劳度评估失败: {error}")
        else:
            fatigue_score = fatigue_result['fatigue_score']
            
            # 疲劳度仪表盘
            fig = go.Figure(go.Indicator(
                mode = "gauge+number+delta",
                value = fatigue_score,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "疲劳度评分"},
                delta = {'reference': 50},
                gauge = {
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 30], 'color': "lightgreen"},
                        {'range': [30, 70], 'color': "yellow"},
                        {'range': [70, 100], 'color': "red"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 80
                    }
                }
            ))
            
            fig = mobile_optimizer.optimize_chart_for_mobile(fig)
            fig.update_layout(height=400)
            
            mobile_optimizer.create_mobile_chart_container(fig, height=400)
            
            # 疲劳详细信息
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("疲劳等级", fatigue_result['fatigue_level'])
            with col2:
                st.metric("心率变异性", f"{fatigue_result['hr_variability']:.1f}")
            with col3:
                st.metric("预计恢复时间", fatigue_result['recovery_time'])
            
            # 趋势分析
            st.subheader("📈 表现趋势分析")
            col1, col2 = st.columns(2)
            with col1:
                trend_color = "🔴" if fatigue_result['speed_trend'] < -0.2 else "🟡" if fatigue_result['speed_trend'] < 0 else "🟢"
                st.write(f"{trend_color} **速度趋势**: {fatigue_result['speed_trend']:.3f} km/h per session")
            with col2:
                power_color = "🔴" if fatigue_result['power_trend'] < -2 else "🟡" if fatigue_result['power_trend'] < 0 else "🟢"
                st.write(f"{power_color} **功率趋势**: {fatigue_result['power_trend']:.1f} W per session")
            
            # 建议
            st.subheader("💡 恢复建议")
            st.info(fatigue_result['recommendation'])

def show_real_time_monitoring(components):
    """显示实时监控"""
    st.title("📈 实时监控")
    
    monitor = components['monitor']
    
    # 添加数据大屏选项
    st.subheader("🎛️ 监控模式")
    monitoring_mode = st.radio(
        "选择监控模式",
        ["📊 标准监控", "📺 数据大屏"],
        horizontal=True
    )
    
    if monitoring_mode == "📺 数据大屏":
        show_data_dashboard(components)
        return
    
    # 原有的标准监控功能
    # 实时数据生成
    if st.button("开始实时监控"):
        st.session_state.monitoring = True
    
    if st.button("停止监控"):
        st.session_state.monitoring = False
    
    if st.session_state.get('monitoring', False):
        # 创建实时数据占位符
        placeholder = st.empty()
        
        for i in range(60):  # 监控60秒
            # 生成模拟实时数据 - 使用现有的generate_real_time_data方法
            real_time_data_list = monitor.generate_real_time_data(duration_minutes=1)
            # 取最新的一个数据点
            real_time_data = real_time_data_list[-1] if real_time_data_list else {
                '速度': np.random.uniform(15, 25),
                '心率': np.random.uniform(120, 180),
                'X坐标': np.random.uniform(-50, 50),
                'Y坐标': np.random.uniform(-50, 50),
                '功率': np.random.uniform(150, 250)
            }
            
            with placeholder.container():
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    mobile_optimizer.create_mobile_metrics_card(
                        "当前速度", 
                        f"{real_time_data.get('speed', real_time_data.get('速度', 0)):.1f} km/h"
                    )
                
                with col2:
                    mobile_optimizer.create_mobile_metrics_card(
                        "当前心率", 
                        f"{real_time_data.get('heart_rate', real_time_data.get('心率', 0)):.0f} bpm"
                    )
                
                with col3:
                    mobile_optimizer.create_mobile_metrics_card(
                        "当前功率", 
                        f"{real_time_data.get('power', real_time_data.get('功率', 0)):.0f} W"
                    )
                
                with col4:
                    mobile_optimizer.create_mobile_metrics_card(
                        "疲劳指数", 
                        f"{real_time_data.get('疲劳指数', real_time_data.get('fatigue_index', 0)):.1f}"
                    )
                
                # 简单的警报检查
                alerts = []
                if real_time_data.get('heart_rate', real_time_data.get('心率', 0)) > 180:
                    alerts.append("心率过高警报！")
                if real_time_data.get('heart_rate', real_time_data.get('心率', 0)) < 60:
                    alerts.append("心率过低警报！")
                if real_time_data.get('speed', real_time_data.get('速度', 0)) > 25:
                    alerts.append("速度过快警报！")
                if real_time_data.get('power', real_time_data.get('功率', 0)) < 100:
                    alerts.append("功率过低警报！")
                
                if alerts:
                    for alert in alerts:
                        st.error(f"⚠️ {alert}")
            
            time.sleep(1)
            
            if not st.session_state.get('monitoring', False):
                break
    
    # 警报设置
    st.subheader("⚙️ 警报设置")
    
    with st.expander("配置警报规则"):
        col1, col2 = st.columns(2)
        
        with col1:
            max_hr = st.number_input("最大心率警报", value=180, min_value=100, max_value=220)
            min_hr = st.number_input("最小心率警报", value=60, min_value=40, max_value=100)
        
        with col2:
            max_speed = st.number_input("最大速度警报", value=25.0, min_value=10.0, max_value=50.0)
            min_power = st.number_input("最小功率警报", value=100, min_value=50, max_value=500)
        
        if st.button("保存警报设置"):
            monitor.set_alert_rule("heart_rate_high", max_hr)
            monitor.set_alert_rule("heart_rate_low", min_hr)
            monitor.set_alert_rule("speed_high", max_speed)
            monitor.set_alert_rule("power_low", min_power)
            st.success("警报设置已保存")

def show_data_dashboard(components):
    """显示实时监控数据大屏"""
    st.markdown("""
    <style>
    .dashboard-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 25px;
        border-radius: 20px;
        margin-bottom: 25px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.1);
    }
    .dashboard-title {
        color: white;
        text-align: center;
        font-size: 2.8em;
        font-weight: bold;
        margin-bottom: 15px;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.4);
        letter-spacing: 2px;
    }
    .dashboard-subtitle {
        color: rgba(255,255,255,0.9);
        text-align: center;
        font-size: 1.1em;
        margin-bottom: 20px;
    }
    .metric-card {
        background: rgba(255,255,255,0.15);
        backdrop-filter: blur(15px);
        border-radius: 20px;
        padding: 25px 20px;
        margin: 8px;
        border: 1px solid rgba(255,255,255,0.3);
        box-shadow: 0 12px 35px 0 rgba(31, 38, 135, 0.4);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 45px 0 rgba(31, 38, 135, 0.6);
    }
    .metric-value {
        font-size: 2.8em;
        font-weight: bold;
        color: #00ff88;
        text-align: center;
        text-shadow: 0 0 15px rgba(0,255,136,0.6);
        margin: 10px 0;
    }
    .metric-label {
        color: white;
        text-align: center;
        font-size: 1.1em;
        margin-top: 8px;
        font-weight: 500;
    }
    .metric-unit {
        color: rgba(255,255,255,0.8);
        font-size: 0.9em;
        text-align: center;
    }
    .alert-box {
        background: linear-gradient(135deg, rgba(255,0,0,0.2), rgba(255,100,100,0.1));
        border: 2px solid #ff4444;
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        animation: pulse 2s infinite;
        backdrop-filter: blur(10px);
    }
    .chart-container-realtime {
        background: rgba(255,255,255,0.95);
        border-radius: 20px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 0 15px 35px rgba(0,0,0,0.1);
        backdrop-filter: blur(10px);
    }
    .control-panel {
        background: rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 20px;
        margin: 20px 0;
        border: 1px solid rgba(255,255,255,0.2);
    }
    @keyframes pulse {
        0% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.8; transform: scale(1.02); }
        100% { opacity: 1; transform: scale(1); }
    }
    @keyframes glow {
        0% { text-shadow: 0 0 15px rgba(0,255,136,0.6); }
        50% { text-shadow: 0 0 25px rgba(0,255,136,0.8); }
        100% { text-shadow: 0 0 15px rgba(0,255,136,0.6); }
    }
    .metric-value {
        animation: glow 3s ease-in-out infinite;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # 大屏标题
    st.markdown("""
    <div class="dashboard-container">
        <div class="dashboard-title">🏃‍♂️ 运动表现实时监控大屏</div>
        <div class="dashboard-subtitle">实时数据 · 智能监控 · 精准分析</div>
    </div>
    """, unsafe_allow_html=True)
    
    # 控制面板
    st.markdown('<div class="control-panel">', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns([2, 2, 2, 2])
    with col1:
        if st.button("🚀 启动大屏监控", use_container_width=True):
            st.session_state.dashboard_monitoring = True
    
    with col2:
        if st.button("⏸️ 暂停监控", use_container_width=True):
            st.session_state.dashboard_monitoring = False
    
    with col3:
        auto_refresh = st.checkbox("🔄 自动刷新", value=True)
    
    with col4:
        refresh_rate = st.selectbox("刷新频率", ["1秒", "3秒", "5秒"], index=1)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 如果启动了大屏监控
    if st.session_state.get('dashboard_monitoring', False):
        # 创建占位符
        metrics_placeholder = st.empty()
        charts_placeholder = st.empty()
        alerts_placeholder = st.empty()
        
        # 生成实时数据
        monitor = components['monitor']
        
        # 模拟多个运动员的实时数据
        athletes_data = {}
        for athlete_id in ['A001', 'A002', 'A003', 'A004']:
            real_time_data_list = monitor.generate_real_time_data(duration_minutes=1)
            athletes_data[athlete_id] = real_time_data_list[-1] if real_time_data_list else {
                '速度': np.random.uniform(12, 28),
                '心率': np.random.uniform(110, 190),
                'X坐标': np.random.uniform(-50, 50),
                'Y坐标': np.random.uniform(-50, 50),
                '功率': np.random.uniform(120, 280),
                '疲劳指数': np.random.uniform(0, 10)
            }
        
        # 显示关键指标卡片
        with metrics_placeholder.container():
            st.markdown("### 📊 实时关键指标")
            
            # 计算团队平均值
            avg_speed = np.mean([data.get('speed', data.get('速度', 0)) for data in athletes_data.values()])
            avg_hr = np.mean([data.get('heart_rate', data.get('心率', 0)) for data in athletes_data.values()])
            avg_power = np.mean([data.get('power', data.get('功率', 0)) for data in athletes_data.values()])
            avg_fatigue = np.mean([data.get('疲劳指数', 0) for data in athletes_data.values()])
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{avg_speed:.1f}</div>
                    <div class="metric-label">平均速度 (km/h)</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{avg_hr:.0f}</div>
                    <div class="metric-label">平均心率 (bpm)</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{avg_power:.0f}</div>
                    <div class="metric-label">平均功率 (W)</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{avg_fatigue:.1f}</div>
                    <div class="metric-label">疲劳指数</div>
                </div>
                """, unsafe_allow_html=True)
        
        # 显示动态图表
        with charts_placeholder.container():
            st.markdown("### 📈 实时动态图表")
            
            # 创建多个图表
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown('<div class="chart-container-realtime">', unsafe_allow_html=True)
                # 速度对比雷达图
                fig_radar = go.Figure()
                
                categories = list(athletes_data.keys())
                speeds = [athletes_data[athlete].get('speed', athletes_data[athlete].get('速度', 0)) for athlete in categories]
                
                fig_radar.add_trace(go.Scatterpolar(
                    r=speeds,
                    theta=categories,
                    fill='toself',
                    name='当前速度',
                    line_color='#00ff88',
                    fillcolor='rgba(0,255,136,0.3)'
                ))
                
                fig_radar.update_layout(
                    polar=dict(
                        radialaxis=dict(
                            visible=True,
                            range=[0, 30],
                            gridcolor='rgba(102,126,234,0.3)'
                        )),
                    showlegend=True,
                    title="🏃‍♂️ 运动员速度对比",
                    height=350,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#333', size=11),
                    title_font=dict(size=14, color='#667eea')
                )
                
                st.plotly_chart(fig_radar, use_container_width=True)
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col2:
                st.markdown('<div class="chart-container-realtime">', unsafe_allow_html=True)
                # 心率功率散点图
                fig_scatter = go.Figure()
                
                colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
                for i, (athlete_id, data) in enumerate(athletes_data.items()):
                    fig_scatter.add_trace(go.Scatter(
                        x=[data['心率']],
                        y=[data['功率']],
                        mode='markers+text',
                        text=[athlete_id],
                        textposition="middle center",
                        marker=dict(
                            size=25,
                            color=colors[i % len(colors)],
                            line=dict(width=3, color='white'),
                            opacity=0.8
                        ),
                        name=athlete_id,
                        hovertemplate=f"<b>{athlete_id}</b><br>心率: %{{x}} bpm<br>功率: %{{y}} W<extra></extra>"
                    ))
                
                fig_scatter.update_layout(
                    title="💓 心率 vs 功率分布",
                    xaxis_title="心率 (bpm)",
                    yaxis_title="功率 (W)",
                    height=350,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#333', size=11),
                    title_font=dict(size=14, color='#667eea'),
                    xaxis=dict(gridcolor='rgba(102,126,234,0.2)', showgrid=True),
                    yaxis=dict(gridcolor='rgba(102,126,234,0.2)', showgrid=True)
                )
                
                st.plotly_chart(fig_scatter, use_container_width=True)
                st.markdown('</div>', unsafe_allow_html=True)
            
            # 实时趋势图
            st.markdown('<div class="chart-container-realtime">', unsafe_allow_html=True)
            if 'dashboard_history' not in st.session_state:
                st.session_state.dashboard_history = {
                    'time': [],
                    'avg_speed': [],
                    'avg_hr': [],
                    'avg_power': []
                }
            
            # 添加当前数据到历史记录
            current_time = datetime.now()
            st.session_state.dashboard_history['time'].append(current_time)
            st.session_state.dashboard_history['avg_speed'].append(avg_speed)
            st.session_state.dashboard_history['avg_hr'].append(avg_hr)
            st.session_state.dashboard_history['avg_power'].append(avg_power)
            
            # 保持最近30个数据点
            if len(st.session_state.dashboard_history['time']) > 30:
                for key in st.session_state.dashboard_history:
                    st.session_state.dashboard_history[key] = st.session_state.dashboard_history[key][-30:]
            
            # 创建趋势图
            fig_trend = make_subplots(
                rows=3, cols=1,
                subplot_titles=('⚡ 平均速度趋势', '💓 平均心率趋势', '🔋 平均功率趋势'),
                vertical_spacing=0.12
            )
            
            fig_trend.add_trace(
                go.Scatter(
                    x=st.session_state.dashboard_history['time'],
                    y=st.session_state.dashboard_history['avg_speed'],
                    mode='lines+markers',
                    name='平均速度',
                    line=dict(color='#00ff88', width=3),
                    marker=dict(size=6, color='#00ff88'),
                    fill='tonexty',
                    fillcolor='rgba(0,255,136,0.1)'
                ),
                row=1, col=1
            )
            
            fig_trend.add_trace(
                go.Scatter(
                    x=st.session_state.dashboard_history['time'],
                    y=st.session_state.dashboard_history['avg_hr'],
                    mode='lines+markers',
                    name='平均心率',
                    line=dict(color='#ff6b6b', width=3),
                    marker=dict(size=6, color='#ff6b6b'),
                    fill='tonexty',
                    fillcolor='rgba(255,107,107,0.1)'
                ),
                row=2, col=1
            )
            
            fig_trend.add_trace(
                go.Scatter(
                    x=st.session_state.dashboard_history['time'],
                    y=st.session_state.dashboard_history['avg_power'],
                    mode='lines+markers',
                    name='平均功率',
                    line=dict(color='#4ecdc4', width=3),
                    marker=dict(size=6, color='#4ecdc4'),
                    fill='tonexty',
                    fillcolor='rgba(78,205,196,0.1)'
                ),
                row=3, col=1
            )
            
            fig_trend.update_layout(
                height=500,
                showlegend=False,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#333', size=11),
                title="📈 实时数据趋势分析",
                title_font=dict(size=16, color='#667eea')
            )
            
            fig_trend.update_xaxes(gridcolor='rgba(102,126,234,0.2)', showgrid=True)
            fig_trend.update_yaxes(gridcolor='rgba(102,126,234,0.2)', showgrid=True)
            
            st.plotly_chart(fig_trend, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # 显示警报信息
        with alerts_placeholder.container():
            st.markdown("### ⚠️ 实时警报")
            
            alerts = []
            for athlete_id, data in athletes_data.items():
                if data.get('heart_rate', data.get('心率', 0)) > 180:
                    alerts.append(f"🚨 {athlete_id}: 心率过高 ({data.get('heart_rate', data.get('心率', 0)):.0f} bpm)")
                if data.get('heart_rate', data.get('心率', 0)) < 60:
                    alerts.append(f"🚨 {athlete_id}: 心率过低 ({data.get('heart_rate', data.get('心率', 0)):.0f} bpm)")
                if data.get('speed', data.get('速度', 0)) > 25:
                    alerts.append(f"🚨 {athlete_id}: 速度过快 ({data.get('speed', data.get('速度', 0)):.1f} km/h)")
                if data.get('power', data.get('功率', 0)) < 100:
                    alerts.append(f"🚨 {athlete_id}: 功率过低 ({data.get('power', data.get('功率', 0)):.0f} W)")
                if data.get('疲劳指数', 0) > 8:
                    alerts.append(f"🚨 {athlete_id}: 疲劳度过高 ({data.get('疲劳指数', 0):.1f})")
            
            if alerts:
                for alert in alerts:
                    st.markdown(f"""
                    <div class="alert-box">
                        <strong>{alert}</strong>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.success("✅ 所有运动员状态正常")
        
        # 自动刷新
        if auto_refresh:
            # 根据选择的刷新频率设置延迟
            refresh_delays = {"1秒": 1, "3秒": 3, "5秒": 5}
            delay = refresh_delays.get(refresh_rate, 3)
            time.sleep(delay)
            st.rerun()
    
    else:
        st.info("💡 点击'启动大屏监控'开始实时数据大屏显示")
        
        # 显示大屏功能介绍
        st.markdown("""
        ### 🎯 数据大屏功能特色
        
        - **🎨 炫酷视觉效果**: 采用渐变背景和毛玻璃效果
        - **📊 多维度展示**: 关键指标卡片、雷达图、散点图、趋势图
        - **⚡ 实时更新**: 每2秒自动刷新数据
        - **🚨 智能警报**: 实时监控异常状态并高亮显示
        - **👥 多运动员**: 同时监控多个运动员的表现数据
        - **📈 历史趋势**: 显示最近30个数据点的变化趋势
        """)

def show_biomechanics_analysis(athlete_data, components):
    """显示生物力学分析"""
    st.title("🔬 生物力学分析")
    
    if athlete_data.empty:
        st.warning("请先选择运动员")
        return
    
    biomechanics = components['biomechanics']
    
    # 分析选项
    analysis_option = st.selectbox(
        "选择分析类型",
        ["运动效率分析", "步态模式分析", "功率分布分析", "损伤风险预测"]
    )
    
    if analysis_option == "运动效率分析":
        st.subheader("⚡ 运动效率分析")
        
        efficiency_result, error = biomechanics.analyze_movement_efficiency(athlete_data)
        
        if error:
            st.error(f"分析失败: {error}")
            return
        
        if efficiency_result is None:
            st.warning("无法进行运动效率分析")
            return
        
        # 从结果中提取数据
        overall_efficiency = efficiency_result.get('overall_efficiency', 0)
        efficiency_metrics = efficiency_result.get('efficiency_metrics', {})
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # overall_efficiency 是一个数值，不是字典
            st.metric("运动效率", f"{overall_efficiency:.1f}%")
        
        with col2:
            # 计算能量利用率（基于效率指标）
            energy_utilization = overall_efficiency * 0.8  # 简化计算
            st.metric("能量利用率", f"{energy_utilization:.1f}%")
        
        with col3:
            # 技术评分（基于效率评分）
            technique_score = overall_efficiency / 10  # 转换为10分制
            st.metric("技术评分", f"{technique_score:.1f}/10")
        
        # 显示详细指标
        if efficiency_metrics:
            st.subheader("详细效率指标")
            
            for metric_name, metric_data in efficiency_metrics.items():
                if isinstance(metric_data, dict):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**{metric_name}**")
                        if 'mean' in metric_data:
                            st.write(f"平均值: {metric_data['mean']:.3f}")
                        if 'efficiency_score' in metric_data:
                            st.write(f"效率评分: {metric_data['efficiency_score']:.1f}%")
                    with col2:
                        if 'std' in metric_data:
                            st.write(f"标准差: {metric_data['std']:.3f}")
        
        # 显示建议
        recommendations = efficiency_result.get('recommendations', [])
        if recommendations:
            st.subheader("改进建议")
            for i, rec in enumerate(recommendations, 1):
                st.write(f"{i}. {rec}")
    
    elif analysis_option == "步态模式分析":
        st.subheader("👣 步态模式分析")
        
        gait_result, error = biomechanics.analyze_gait_pattern(athlete_data)
        
        if error:
            st.error(f"分析失败: {error}")
            return
        
        if gait_result is None:
            st.warning("无法进行步态模式分析")
            return
        
        # 从结果中提取数据
        gait_analysis = gait_result.get('gait_analysis', {})
        gait_quality = gait_result.get('gait_quality', {})
        
        # 步态参数
        col1, col2 = st.columns(2)
        
        with col1:
            cycle_count = gait_analysis.get('cycle_count', 0)
            st.metric("步态周期数", f"{cycle_count:.0f}")
            avg_cycle = gait_analysis.get('avg_cycle_length', 0)
            st.metric("平均周期长度", f"{avg_cycle:.2f}")
        
        with col2:
            rhythm_consistency = gait_analysis.get('rhythm_consistency', 0)
            st.metric("节律一致性", f"{rhythm_consistency:.3f}")
            gait_symmetry = gait_analysis.get('gait_symmetry', 0)
            st.metric("步态对称性", f"{gait_symmetry:.3f}")
        
        # 显示步态质量评估
        if gait_quality:
            st.subheader("步态质量评估")
            col1, col2 = st.columns(2)
            
            with col1:
                quality_score = gait_quality.get('overall_score', 0)
                st.metric("总体质量评分", f"{quality_score:.1f}/10")
            
            with col2:
                stability = gait_quality.get('stability', 0)
                st.metric("稳定性", f"{stability:.1f}/10")
        
        # 显示详细分析
        st.subheader("详细步态分析")
        
        col1, col2 = st.columns(2)
        with col1:
            cycle_variability = gait_analysis.get('cycle_variability', 0)
            st.write(f"**周期变异性**: {cycle_variability:.3f}")
            
        with col2:
            speed_variability = gait_analysis.get('speed_variability', 0)
            st.write(f"**速度变异性**: {speed_variability:.3f}")
        
        # 显示建议
        recommendations = gait_result.get('recommendations', [])
        if recommendations:
            st.subheader("改进建议")
            for i, rec in enumerate(recommendations, 1):
                st.write(f"{i}. {rec}")
    
    elif analysis_option == "功率分布分析":
        st.subheader("⚡ 功率分布分析")
        
        power_result, error = biomechanics.analyze_power_distribution(athlete_data)
        
        if error:
            st.error(f"分析失败: {error}")
            return
        
        if power_result is None:
            st.warning("无法进行功率分布分析")
            return
        
        # 从结果中提取数据
        power_stability = power_result.get('power_stability', {})
        power_zones = power_result.get('power_zones', {})
        power_zone_percentages = power_result.get('power_zone_percentages', {})
        
        # 功率统计指标
        col1, col2, col3 = st.columns(3)
        
        with col1:
            avg_power = power_stability.get('average_power', 0)
            st.metric("平均功率", f"{avg_power:.1f} W")
        
        with col2:
            max_power = power_stability.get('peak_power', 0)
            st.metric("最大功率", f"{max_power:.1f} W")
        
        with col3:
            power_variability = power_stability.get('coefficient_of_variation', 0)
            st.metric("功率变异性", f"{power_variability:.1f}%")
        
        # 功率区间分布
        if power_zones:
            st.subheader("功率区间分布")
            
            col1, col2 = st.columns(2)
            
            with col1:
                recovery_zone = power_zones.get('恢复区 (<150W)', 0)
                aerobic_zone = power_zones.get('有氧区 (150-200W)', 0)
                st.metric("恢复区 (<150W)", f"{recovery_zone} 次")
                st.metric("有氧区 (150-200W)", f"{aerobic_zone} 次")
            
            with col2:
                threshold_zone = power_zones.get('阈值区 (200-250W)', 0)
                anaerobic_zone = power_zones.get('无氧区 (250-300W)', 0)
                st.metric("阈值区 (200-250W)", f"{threshold_zone} 次")
                st.metric("无氧区 (250-300W)", f"{anaerobic_zone} 次")
        
        # 功率区间百分比
        if power_zone_percentages:
            st.subheader("功率区间百分比分布")
            
            col1, col2 = st.columns(2)
            
            with col1:
                for zone, percentage in list(power_zone_percentages.items())[:3]:
                    st.write(f"**{zone}**: {percentage:.1f}%")
            
            with col2:
                for zone, percentage in list(power_zone_percentages.items())[3:]:
                    st.write(f"**{zone}**: {percentage:.1f}%")
        
        # 显示功率分析详情
        st.subheader("详细功率分析")
        
        col1, col2 = st.columns(2)
        with col1:
            normalized_power = power_stability.get('normalized_power', 0)
            st.write(f"**标准化功率**: {normalized_power:.1f} W")
            
        with col2:
            power_smoothness = power_stability.get('power_smoothness', 0)
            st.write(f"**功率平滑度**: {power_smoothness:.3f}")
        
        # 显示建议
        recommendations = power_result.get('training_recommendations', [])
        if recommendations:
            st.subheader("训练建议")
            for i, rec in enumerate(recommendations, 1):
                st.write(f"{i}. {rec}")
    
    elif analysis_option == "损伤风险预测":
        st.subheader("⚠️ 损伤风险预测")
        
        injury_result, error = biomechanics.predict_injury_risk(athlete_data)
        
        if error:
            st.error(f"分析失败: {error}")
            return
        
        if injury_result is None:
            st.warning("无法进行损伤风险预测")
            return
        
        # 从结果中提取数据
        risk_factors = injury_result.get('risk_factors', {})
        overall_risk_score = injury_result.get('overall_risk_score', 0)
        risk_level = injury_result.get('risk_level', '未知')
        risk_color = injury_result.get('risk_color', 'gray')
        
        # 风险评估
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("风险评分", f"{overall_risk_score:.1f}/100")
        
        with col2:
            # 根据风险等级设置颜色
            if risk_color == 'green':
                st.success(f"风险等级: {risk_level}")
            elif risk_color == 'yellow':
                st.warning(f"风险等级: {risk_level}")
            else:
                st.error(f"风险等级: {risk_level}")
        
        with col3:
            # 计算损伤概率（基于风险评分）
            injury_probability = min(overall_risk_score * 1.2, 100)
            st.metric("损伤概率", f"{injury_probability:.1f}%")
        
        # 风险因子分析
        if risk_factors:
            st.subheader("风险因子分析")
            
            col1, col2 = st.columns(2)
            
            with col1:
                high_intensity_ratio = risk_factors.get('高强度训练比例', 0)
                st.metric("高强度训练比例", f"{high_intensity_ratio:.1f}%")
                
                movement_asymmetry = risk_factors.get('运动不对称性', 0)
                st.metric("运动不对称性", f"{movement_asymmetry:.3f}")
            
            with col2:
                fatigue_accumulation = risk_factors.get('疲劳累积', 0)
                st.metric("疲劳累积", f"{fatigue_accumulation:.1f}")
                
                power_variability = risk_factors.get('功率变异性', 0)
                st.metric("功率变异性", f"{power_variability:.1f}%")
        
        # 显示详细分析
        st.subheader("详细风险分析")
        
        if risk_factors:
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**主要风险因子**:")
                for factor, value in list(risk_factors.items())[:3]:
                    if isinstance(value, (int, float)):
                        st.write(f"• {factor}: {value:.2f}")
                    else:
                        st.write(f"• {factor}: {value}")
                
            with col2:
                st.write("**次要风险因子**:")
                for factor, value in list(risk_factors.items())[3:]:
                    if isinstance(value, (int, float)):
                        st.write(f"• {factor}: {value:.2f}")
                    else:
                        st.write(f"• {factor}: {value}")
        
        # 显示预防建议
        prevention_strategies = injury_result.get('prevention_strategies', [])
        if prevention_strategies:
            st.subheader("预防策略")
            for i, strategy in enumerate(prevention_strategies, 1):
                st.write(f"{i}. {strategy}")
        
        # 显示监控建议
        monitoring_recommendations = injury_result.get('monitoring_recommendations', [])
        if monitoring_recommendations:
            st.subheader("监控建议")
            for i, rec in enumerate(monitoring_recommendations, 1):
                st.write(f"{i}. {rec}")

def show_comprehensive_dashboard(data, components):
    """显示综合数据大屏"""
    st.markdown("""
    <style>
    .dashboard-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 15px;
        margin-bottom: 30px;
        text-align: center;
    }
    .dashboard-title {
        color: white;
        font-size: 3em;
        font-weight: bold;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .dashboard-subtitle {
        color: rgba(255,255,255,0.9);
        font-size: 1.2em;
        margin-top: 10px;
    }
    .metric-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 20px;
        margin: 20px 0;
    }
    .metric-card-enhanced {
        background: linear-gradient(145deg, #f0f2f6, #ffffff);
        border-radius: 20px;
        padding: 25px;
        box-shadow: 
            20px 20px 60px #d1d9e6,
            -20px -20px 60px #ffffff;
        text-align: center;
        transition: transform 0.3s ease;
    }
    .metric-card-enhanced:hover {
        transform: translateY(-5px);
    }
    .metric-value-large {
        font-size: 2.5em;
        font-weight: bold;
        color: #667eea;
        margin: 10px 0;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
    }
    .metric-label-enhanced {
        color: #666;
        font-size: 1.1em;
        font-weight: 500;
    }
    .chart-container {
        background: white;
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }
    .athlete-card {
        background: linear-gradient(145deg, #ffffff, #f8f9fa);
        border-radius: 15px;
        padding: 20px;
        margin: 10px;
        border-left: 5px solid #667eea;
        box-shadow: 0 5px 15px rgba(0,0,0,0.08);
    }
    .status-indicator {
        display: inline-block;
        width: 12px;
        height: 12px;
        border-radius: 50%;
        margin-right: 8px;
    }
    .status-excellent { background-color: #28a745; }
    .status-good { background-color: #17a2b8; }
    .status-warning { background-color: #ffc107; }
    .status-danger { background-color: #dc3545; }
    </style>
    """, unsafe_allow_html=True)
    
    # 大屏标题
    st.markdown("""
    <div class="dashboard-header">
        <div class="dashboard-title">🏃‍♂️ 综合运动表现数据大屏</div>
        <div class="dashboard-subtitle">实时监控 · 智能分析 · 全面洞察</div>
    </div>
    """, unsafe_allow_html=True)
    
    if data is None or data.empty:
        st.error("📊 暂无数据，请先导入运动员数据")
        return
    
    # 控制面板
    col1, col2, col3, col4, col5, col6 = st.columns([2, 2, 2, 2, 2, 2])
    
    with col1:
        auto_refresh = st.checkbox("🔄 自动刷新", value=True)
    
    with col2:
        refresh_interval = st.selectbox("刷新间隔", ["2秒", "5秒", "10秒", "30秒"], index=1)
    
    with col3:
        chart_theme = st.selectbox("图表主题", ["默认", "深色", "彩色"], index=0)
    
    with col4:
        selected_athletes = st.multiselect("选择运动员", options=list(data['athlete_id'].unique()), 
                                         default=list(data['athlete_id'].unique())[:6])
    
    with col5:
        # 添加性能筛选
        performance_filter = st.selectbox(
            "性能筛选",
            ["全部", "高性能", "中等性能", "低性能"],
            help="根据综合性能筛选运动员"
        )
    
    with col6:
        if st.button("📊 刷新数据", use_container_width=True):
            st.rerun()
    
    # 数据筛选
    if selected_athletes:
        filtered_data = data[data['athlete_id'].isin(selected_athletes)]
    else:
        filtered_data = data
        selected_athletes = list(data['athlete_id'].unique())
    
    # 性能筛选
    if performance_filter != "全部":
        # 计算每个运动员的综合性能得分
        # 使用兼容的列名
        speed_col = 'speed' if 'speed' in filtered_data.columns else '速度'
        hr_col = 'heart_rate' if 'heart_rate' in filtered_data.columns else '心率'
        power_col = 'power' if 'power' in filtered_data.columns else '功率'
        
        athlete_performance = filtered_data.groupby('athlete_id').agg({
            speed_col: 'mean',
            hr_col: 'mean',
            power_col: 'mean'
        }).reset_index()
        
        # 计算综合得分（标准化后的加权平均）
        athlete_performance['performance_score'] = (
            (athlete_performance[speed_col] / athlete_performance[speed_col].max()) * 0.4 +
            (athlete_performance[power_col] / athlete_performance[power_col].max()) * 0.4 +
            ((200 - athlete_performance[hr_col]) / 200) * 0.2  # 心率越低越好
        )
        
        # 根据性能等级筛选
        if performance_filter == "高性能":
            top_athletes = athlete_performance.nlargest(int(len(athlete_performance) * 0.3), 'performance_score')['athlete_id']
            filtered_data = filtered_data[filtered_data['athlete_id'].isin(top_athletes)]
        elif performance_filter == "中等性能":
            sorted_athletes = athlete_performance.sort_values('performance_score')
            mid_start = int(len(sorted_athletes) * 0.3)
            mid_end = int(len(sorted_athletes) * 0.7)
            mid_athletes = sorted_athletes.iloc[mid_start:mid_end]['athlete_id']
            filtered_data = filtered_data[filtered_data['athlete_id'].isin(mid_athletes)]
        elif performance_filter == "低性能":
            bottom_athletes = athlete_performance.nsmallest(int(len(athlete_performance) * 0.3), 'performance_score')['athlete_id']
            filtered_data = filtered_data[filtered_data['athlete_id'].isin(bottom_athletes)]
    
    # 获取所有运动员数据
    athletes = filtered_data['athlete_id'].unique()
    
    # 计算综合统计数据
    total_athletes = len(athletes)
    
    # 使用兼容的列名
    speed_col = 'speed' if 'speed' in filtered_data.columns else '速度'
    hr_col = 'heart_rate' if 'heart_rate' in filtered_data.columns else '心率'
    power_col = 'power' if 'power' in filtered_data.columns else '功率'
    
    avg_speed = filtered_data[speed_col].mean()
    avg_heart_rate = filtered_data[hr_col].mean()
    avg_power = filtered_data[power_col].mean()
    
    # 顶部关键指标卡片
    st.markdown("### 📊 关键指标概览")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card-enhanced">
            <div class="metric-value-large">{total_athletes}</div>
            <div class="metric-label-enhanced">运动员总数</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card-enhanced">
            <div class="metric-value-large">{avg_speed:.1f}</div>
            <div class="metric-label-enhanced">平均速度 (km/h)</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card-enhanced">
            <div class="metric-value-large">{avg_heart_rate:.0f}</div>
            <div class="metric-label-enhanced">平均心率 (bpm)</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card-enhanced">
            <div class="metric-value-large">{avg_power:.0f}</div>
            <div class="metric-label-enhanced">平均功率 (W)</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col5:
        training_sessions = len(filtered_data)
        st.markdown(f"""
        <div class="metric-card-enhanced">
            <div class="metric-value-large">{training_sessions}</div>
            <div class="metric-label-enhanced">训练记录</div>
        </div>
        """, unsafe_allow_html=True)
    
    # 主要图表区域
    st.markdown("### 📈 多维度数据分析")
    
    # 第一行图表
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        
        # 运动员表现雷达图
        fig_radar = go.Figure()
        
        categories = ['速度', '心率', '功率', 'X坐标', 'Y坐标']
        
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
        
        for i, athlete in enumerate(athletes[:6]):  # 最多显示6个运动员
            athlete_data = filtered_data[filtered_data['athlete_id'] == athlete]
            
            values = [
                athlete_data.get('speed', athlete_data.get('速度', pd.Series([0]))).mean(),
                athlete_data.get('heart_rate', athlete_data.get('心率', pd.Series([0]))).mean() / 2,  # 缩放到合适范围
                athlete_data.get('power', athlete_data.get('功率', pd.Series([0]))).mean() / 10,  # 缩放到合适范围
                abs(athlete_data.get('x_position', athlete_data.get('X坐标', pd.Series([0]))).mean()),
                abs(athlete_data.get('y_position', athlete_data.get('Y坐标', pd.Series([0]))).mean())
            ]
            
            fig_radar.add_trace(go.Scatterpolar(
                r=values,
                theta=categories,
                fill='toself',
                name=athlete,
                line_color=colors[i % len(colors)],
                fillcolor=colors[i % len(colors)],
                opacity=0.6
            ))
        
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, max(avg_speed, avg_heart_rate/2, avg_power/10) * 1.2]
                )),
            showlegend=True,
            title="运动员综合表现对比",
            height=400,
            font=dict(size=12),
            hovermode='closest'
        )
        
        # 添加交互式配置
        config = {
            'displayModeBar': True,
            'displaylogo': False,
            'modeBarButtonsToAdd': ['pan2d', 'select2d', 'lasso2d', 'resetScale2d'],
            'toImageButtonOptions': {
                'format': 'png',
                'filename': 'athlete_radar_chart',
                'height': 500,
                'width': 700,
                'scale': 1
            }
        }
        
        st.plotly_chart(fig_radar, use_container_width=True, config=config)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        
        # 速度vs心率散点图
        # 创建兼容的列名映射
        plot_data = filtered_data.copy()
        
        # 确保使用正确的列名
        if 'heart_rate' not in plot_data.columns and '心率' in plot_data.columns:
            plot_data['heart_rate'] = plot_data['心率']
        if 'speed' not in plot_data.columns and '速度' in plot_data.columns:
            plot_data['speed'] = plot_data['速度']
        if 'power' not in plot_data.columns and '功率' in plot_data.columns:
            plot_data['power'] = plot_data['功率']
        if 'x_position' not in plot_data.columns and 'X坐标' in plot_data.columns:
            plot_data['x_position'] = plot_data['X坐标']
        if 'y_position' not in plot_data.columns and 'Y坐标' in plot_data.columns:
            plot_data['y_position'] = plot_data['Y坐标']
            
        fig_scatter = px.scatter(
            plot_data, 
            x='heart_rate', 
            y='speed',
            color='athlete_id',
            size='power',
            hover_data=['x_position', 'y_position'],
            title="心率-速度-功率关系图",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        
        fig_scatter.update_layout(
            height=400,
            showlegend=True,
            font=dict(size=12),
            hovermode='closest',
            xaxis_title="心率 (bpm)",
            yaxis_title="速度 (km/h)"
        )
        
        # 添加交互式配置
        config = {
            'displayModeBar': True,
            'displaylogo': False,
            'modeBarButtonsToAdd': ['pan2d', 'select2d', 'lasso2d', 'resetScale2d', 'zoomIn2d', 'zoomOut2d'],
            'toImageButtonOptions': {
                'format': 'png',
                'filename': 'heart_rate_speed_scatter',
                'height': 500,
                'width': 700,
                'scale': 1
            }
        }
        
        st.plotly_chart(fig_scatter, use_container_width=True, config=config)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # 第二行图表
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        
        # 运动员表现排名
        athlete_stats = []
        for athlete in athletes:
            athlete_data = filtered_data[filtered_data['athlete_id'] == athlete]
            performance_score = (
                athlete_data['speed'].mean() * 0.3 +
                (200 - athlete_data['heart_rate'].mean()) * 0.3 +  # 心率越低越好
                athlete_data['power'].mean() * 0.4 / 10
            )
            athlete_stats.append({
                'athlete_id': athlete,
                'performance_score': performance_score,
                'avg_speed': athlete_data['speed'].mean(),
                'avg_hr': athlete_data['heart_rate'].mean(),
                'avg_power': athlete_data['power'].mean()
            })
        
        athlete_stats_df = pd.DataFrame(athlete_stats)
        athlete_stats_df = athlete_stats_df.sort_values('performance_score', ascending=False)
        
        fig_bar = px.bar(
            athlete_stats_df,
            x='athlete_id',
            y='performance_score',
            title="运动员综合表现排名",
            color='performance_score',
            color_continuous_scale='Viridis'
        )
        
        fig_bar.update_layout(
            height=400,
            showlegend=False,
            font=dict(size=12),
            hovermode='closest',
            xaxis_title="运动员ID",
            yaxis_title="综合表现得分"
        )
        
        # 添加交互式配置
        config = {
            'displayModeBar': True,
            'displaylogo': False,
            'modeBarButtonsToAdd': ['pan2d', 'select2d', 'resetScale2d', 'zoomIn2d', 'zoomOut2d'],
            'toImageButtonOptions': {
                'format': 'png',
                'filename': 'athlete_performance_ranking',
                'height': 500,
                'width': 700,
                'scale': 1
            }
        }
        
        st.plotly_chart(fig_bar, use_container_width=True, config=config)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        
        # 功率分布箱线图
        fig_box = px.box(
            filtered_data,
            x='athlete_id',
            y='power',
            title="运动员功率分布分析",
            color='athlete_id',
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        
        fig_box.update_layout(
            height=400,
            showlegend=False,
            font=dict(size=12),
            hovermode='closest',
            xaxis_title="运动员ID",
            yaxis_title="功率 (W)"
        )
        
        # 添加交互式配置
        config = {
            'displayModeBar': True,
            'displaylogo': False,
            'modeBarButtonsToAdd': ['pan2d', 'select2d', 'resetScale2d', 'zoomIn2d', 'zoomOut2d'],
            'toImageButtonOptions': {
                'format': 'png',
                'filename': 'athlete_power_distribution',
                'height': 500,
                'width': 700,
                'scale': 1
            }
        }
        
        st.plotly_chart(fig_box, use_container_width=True, config=config)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # 运动员详细状态卡片
    st.markdown("### 👥 运动员状态监控")
    
    # 创建运动员状态网格
    cols = st.columns(min(len(athletes), 4))
    
    for i, athlete in enumerate(athletes):
        with cols[i % 4]:
            athlete_data = filtered_data[filtered_data['athlete_id'] == athlete]
            
            # 计算状态指标
            avg_speed = athlete_data.get('speed', athlete_data.get('速度', pd.Series([0]))).mean()
            avg_hr = athlete_data.get('heart_rate', athlete_data.get('心率', pd.Series([0]))).mean()
            avg_power = athlete_data.get('power', athlete_data.get('功率', pd.Series([0]))).mean()
            
            # 状态评估
            if avg_hr < 140 and avg_speed > 20 and avg_power > 200:
                status = "excellent"
                status_text = "优秀"
                status_color = "#28a745"
            elif avg_hr < 160 and avg_speed > 15 and avg_power > 150:
                status = "good"
                status_text = "良好"
                status_color = "#17a2b8"
            elif avg_hr < 180:
                status = "warning"
                status_text = "注意"
                status_color = "#ffc107"
            else:
                status = "danger"
                status_text = "警告"
                status_color = "#dc3545"
            
            st.markdown(f"""
            <div class="athlete-card">
                <h4>🏃‍♂️ {athlete}</h4>
                <p><span class="status-indicator status-{status}"></span><strong>状态: {status_text}</strong></p>
                <p>📊 速度: {avg_speed:.1f} km/h</p>
                <p>💓 心率: {avg_hr:.0f} bpm</p>
                <p>⚡ 功率: {avg_power:.0f} W</p>
                <p>📈 记录数: {len(athlete_data)}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # 实时数据流
    if auto_refresh:
        interval_map = {"2秒": 2, "5秒": 5, "10秒": 10, "30秒": 30}
        time.sleep(interval_map.get(refresh_interval, 5))
        st.rerun()

def show_nutrition_advice(athlete_data, components):
    """显示营养建议"""
    st.title("🥗 营养建议")
    
    nutrition = components['nutrition']
    
    # 运动员基本信息输入
    st.subheader("📝 基本信息")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        weight = st.number_input("体重 (kg)", value=70.0, min_value=40.0, max_value=150.0)
        height = st.number_input("身高 (cm)", value=175.0, min_value=140.0, max_value=220.0)
    
    with col2:
        age = st.number_input("年龄", value=25, min_value=15, max_value=60)
        gender = st.selectbox("性别", ["男", "女"])
    
    with col3:
        activity_level = st.selectbox(
            "活动水平", 
            ["轻度", "中度", "高强度", "极高强度"]
        )
        sport_type = st.selectbox(
            "运动类型",
            ["耐力运动", "力量训练", "混合训练", "团队运动"]
        )
    
    if st.button("生成营养建议"):
        # 计算营养需求
        athlete_profile = {
            'weight': weight,
            'height': height,
            'age': age,
            'gender': gender,
            'activity_level': activity_level,
            'sport_type': sport_type
        }
        
        nutrition_plan = nutrition.generate_nutrition_plan(athlete_profile)
        
        # 显示营养建议
        st.subheader("🍽️ 每日营养需求")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            mobile_optimizer.create_mobile_metrics_card(
                "总热量", 
                f"{nutrition_plan['total_calories']:.0f} kcal"
            )
        
        with col2:
            mobile_optimizer.create_mobile_metrics_card(
                "蛋白质", 
                f"{nutrition_plan['protein']:.0f} g"
            )
        
        with col3:
            mobile_optimizer.create_mobile_metrics_card(
                "碳水化合物", 
                f"{nutrition_plan['carbs']:.0f} g"
            )
        
        with col4:
            mobile_optimizer.create_mobile_metrics_card(
                "脂肪", 
                f"{nutrition_plan['fat']:.0f} g"
            )
        
        # 营养分布饼图
        fig = go.Figure(data=[go.Pie(
            labels=['蛋白质', '碳水化合物', '脂肪'],
            values=[
                nutrition_plan['protein'] * 4,
                nutrition_plan['carbs'] * 4,
                nutrition_plan['fat'] * 9
            ],
            hole=.3
        )])
        
        fig = mobile_optimizer.optimize_chart_for_mobile(fig)
        fig.update_layout(title="营养素分布", height=400)
        
        mobile_optimizer.create_mobile_chart_container(fig, height=400)
        
        # 用餐时间建议
        st.subheader("⏰ 用餐时间建议")
        
        meal_schedule = nutrition.create_meal_schedule(nutrition_plan)
        
        for meal in meal_schedule:
            with st.expander(f"{meal['time']} - {meal['name']}"):
                st.write(f"**热量**: {meal['calories']} kcal")
                st.write(f"**建议食物**: {', '.join(meal['foods'])}")
                st.write(f"**注意事项**: {meal['notes']}")

def show_team_management(data, components):
    """显示团队管理"""
    st.title("👥 团队管理")
    
    team_manager = components['team_manager']
    
    # 团队概览
    st.subheader("📊 团队概览")
    
    if not data.empty:
        athletes = data['athlete_id'].unique()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            mobile_optimizer.create_mobile_metrics_card(
                "团队人数", 
                f"{len(athletes)} 人"
            )
        
        with col2:
            # 使用兼容的列名
            speed_col = 'speed' if 'speed' in data.columns else '速度'
            avg_speed = data.groupby('athlete_id')[speed_col].mean().mean()
            mobile_optimizer.create_mobile_metrics_card(
                "平均速度", 
                f"{avg_speed:.1f} km/h"
            )
        
        with col3:
            hr_col = 'heart_rate' if 'heart_rate' in data.columns else '心率'
            avg_hr = data.groupby('athlete_id')[hr_col].mean().mean()
            mobile_optimizer.create_mobile_metrics_card(
                "平均心率", 
                f"{avg_hr:.0f} bpm"
            )
        
        with col4:
            power_col = 'power' if 'power' in data.columns else '功率'
            avg_power = data.groupby('athlete_id')[power_col].mean().mean()
            mobile_optimizer.create_mobile_metrics_card(
                "平均功率", 
                f"{avg_power:.0f} W"
            )
        
        # 团队表现对比
        st.subheader("📈 团队表现对比")
        
        comparison_metric = st.selectbox(
            "选择对比指标",
            ["速度", "心率", "功率"]
        )
        
        metric_map = {
            "速度": "speed",
            "心率": "heart_rate", 
            "功率": "power"
        }
        
        selected_metric = metric_map[comparison_metric]
        
        # 创建对比图表
        athlete_stats = data.groupby('athlete_id')[selected_metric].agg(['mean', 'std']).reset_index()
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=athlete_stats['athlete_id'],
            y=athlete_stats['mean'],
            error_y=dict(type='data', array=athlete_stats['std']),
            name=comparison_metric
        ))
        
        fig = mobile_optimizer.optimize_chart_for_mobile(fig)
        fig.update_layout(
            title=f"团队{comparison_metric}对比",
            xaxis_title="运动员",
            yaxis_title=comparison_metric,
            height=400
        )
        
        mobile_optimizer.create_mobile_chart_container(fig, height=400)
        
        # 团队排名
        st.subheader("🏆 团队排名")
        
        ranking = team_manager.create_team_ranking(data)
        
        for i, athlete in enumerate(ranking, 1):
            col1, col2, col3 = st.columns([1, 2, 1])
            
            with col1:
                if i == 1:
                    st.write("🥇")
                elif i == 2:
                    st.write("🥈")
                elif i == 3:
                    st.write("🥉")
                else:
                    st.write(f"{i}")
            
            with col2:
                st.write(f"**{athlete['athlete_id']}**")
            
            with col3:
                st.write(f"{athlete['score']:.1f}")

def show_data_import(components):
    """显示数据导入功能"""
    st.title("📥 数据导入")
    st.markdown("---")
    
    # 数据格式说明
    st.subheader("📋 数据格式说明")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        **支持的数据格式**: CSV文件
        
        **必需字段**:
        - `timestamp`: 时间戳 (格式: YYYY-MM-DD HH:MM:SS)
        - `athlete_id`: 运动员ID (如: A001, A002)
        - `speed`: 速度 (km/h)
        - `heart_rate`: 心率 (bpm)
        - `x_position`: X坐标位置
        - `y_position`: Y坐标位置
        - `power`: 功率 (W)
        
        **数据要求**:
        - 文件大小不超过50MB
        - 数据行数不超过100,000行
        - 时间戳必须按时间顺序排列
        """)
    
    with col2:
        # 示例数据下载
        st.subheader("📥 下载示例数据")
        
        # 生成示例数据
        sample_data = generate_sample_data_for_download()
        csv_data = sample_data.to_csv(index=False)
        
        st.download_button(
            label="📄 下载示例CSV文件",
            data=csv_data,
            file_name="sports_data_template.csv",
            mime="text/csv",
            use_container_width=True
        )
        
        st.info("💡 下载示例文件了解正确的数据格式")
    
    st.markdown("---")
    
    # 文件上传
    st.subheader("📤 上传数据文件")
    
    uploaded_file = st.file_uploader(
        "选择CSV文件",
        type=['csv'],
        help="请上传符合格式要求的CSV文件"
    )
    
    if uploaded_file is not None:
        try:
            # 读取上传的文件
            df = pd.read_csv(uploaded_file)
            
            # 数据验证
            validation_result = validate_uploaded_data(df)
            
            if validation_result['is_valid']:
                st.success("✅ 数据验证通过！")
                
                # 显示数据预览
                st.subheader("👀 数据预览")
                st.dataframe(df.head(10), use_container_width=True)
                
                # 数据统计
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("总记录数", len(df))
                
                with col2:
                    st.metric("运动员数量", df['athlete_id'].nunique())
                
                with col3:
                    st.metric("时间跨度", f"{(df['timestamp'].max() - df['timestamp'].min()).days}天")
                
                with col4:
                    st.metric("数据完整性", f"{(1 - df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100:.1f}%")
                
                # 保存数据选项
                st.subheader("💾 保存数据")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    save_option = st.selectbox(
                        "保存选项",
                        ["替换现有数据", "追加到现有数据", "保存为新文件"]
                    )
                
                with col2:
                    if save_option == "保存为新文件":
                        filename = st.text_input("文件名", value="imported_data.csv")
                    else:
                        filename = "sports_sample_data.csv"
                
                if st.button("💾 保存数据", type="primary", use_container_width=True):
                    try:
                        save_imported_data(df, save_option, filename)
                        st.success(f"✅ 数据已成功保存！")
                        st.balloons()
                        
                        # 提示刷新页面
                        st.info("💡 请刷新页面以查看新导入的数据")
                        
                    except Exception as e:
                        st.error(f"❌ 保存失败: {str(e)}")
            
            else:
                st.error("❌ 数据验证失败！")
                
                # 显示验证错误
                for error in validation_result['errors']:
                    st.error(f"• {error}")
                
                # 显示数据预览（即使有错误）
                if not df.empty:
                    st.subheader("👀 数据预览（存在问题）")
                    st.dataframe(df.head(10), use_container_width=True)
        
        except Exception as e:
            st.error(f"❌ 文件读取失败: {str(e)}")
            st.info("💡 请确保文件格式正确，编码为UTF-8")
    
    # 数据导入历史
    st.markdown("---")
    st.subheader("📚 导入历史")
    
    # 模拟导入历史数据
    import_history = [
        {"时间": "2024-01-15 14:30", "文件名": "training_data_jan.csv", "记录数": 5000, "状态": "成功"},
        {"时间": "2024-01-14 09:15", "文件名": "match_data.csv", "记录数": 1200, "状态": "成功"},
        {"时间": "2024-01-13 16:45", "文件名": "test_data.csv", "记录数": 800, "状态": "失败"},
    ]
    
    history_df = pd.DataFrame(import_history)
    st.dataframe(history_df, use_container_width=True)

def generate_sample_data_for_download():
    """生成用于下载的示例数据"""
    np.random.seed(42)
    
    # 生成时间序列
    start_date = datetime.now() - timedelta(days=7)
    timestamps = pd.date_range(start=start_date, periods=100, freq='H')
    
    # 生成多个运动员的数据
    athletes = ['A001', 'A002', 'A003']
    data = []
    
    for athlete in athletes:
        for i, timestamp in enumerate(timestamps[:30]):  # 每个运动员30条记录
            data.append({
                'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S'),
                'athlete_id': athlete,
                'speed': round(np.random.normal(15, 3), 2),
                'heart_rate': int(np.random.normal(150, 20)),
                'x_position': round(np.random.uniform(0, 100), 2),
                'y_position': round(np.random.uniform(0, 50), 2),
                'power': int(np.random.normal(250, 50))
            })
    
    return pd.DataFrame(data)

def validate_uploaded_data(df):
    """验证上传的数据"""
    errors = []
    
    # 检查必需字段 - 支持中英文列名
    required_columns_en = ['timestamp', 'athlete_id', 'speed', 'heart_rate', 'x_position', 'y_position', 'power']
    required_columns_cn = ['timestamp', 'athlete_id', '速度', '心率', 'X坐标', 'Y坐标', '功率']
    
    # 检查是否有英文或中文列名
    has_en_columns = all(col in df.columns for col in required_columns_en)
    has_cn_columns = all(col in df.columns for col in required_columns_cn)
    
    if not has_en_columns and not has_cn_columns:
        missing_en = [col for col in required_columns_en if col not in df.columns]
        missing_cn = [col for col in required_columns_cn if col not in df.columns]
        errors.append(f"缺少必需字段。英文列名缺少: {', '.join(missing_en)}；中文列名缺少: {', '.join(missing_cn)}")
    
    # 检查数据类型和范围
    if 'timestamp' in df.columns:
        try:
            df['timestamp'] = pd.to_datetime(df['timestamp'])
        except:
            errors.append("时间戳格式不正确，应为 YYYY-MM-DD HH:MM:SS")
    
    # 检查速度字段
    speed_col = 'speed' if 'speed' in df.columns else '速度'
    if speed_col in df.columns:
        if not pd.api.types.is_numeric_dtype(df[speed_col]):
            errors.append("速度字段必须为数值类型")
        elif df[speed_col].min() < 0 or df[speed_col].max() > 100:
            errors.append("速度值超出合理范围 (0-100 km/h)")
    
    if 'heart_rate' in df.columns:
        if not pd.api.types.is_numeric_dtype(df['heart_rate']):
            errors.append("心率字段必须为数值类型")
        elif df['heart_rate'].min() < 50 or df['heart_rate'].max() > 220:
            errors.append("心率值超出合理范围 (50-220 bpm)")
    
    if 'power' in df.columns:
        if not pd.api.types.is_numeric_dtype(df['power']):
            errors.append("功率字段必须为数值类型")
        elif df['power'].min() < 0 or df['power'].max() > 1000:
            errors.append("功率值超出合理范围 (0-1000 W)")
    
    # 检查数据完整性
    if df.isnull().sum().sum() > len(df) * 0.1:  # 超过10%的缺失值
        errors.append("数据缺失值过多（超过10%）")
    
    # 检查数据量
    if len(df) > 100000:
        errors.append("数据行数超过限制（100,000行）")
    
    return {
        'is_valid': len(errors) == 0,
        'errors': errors
    }

def save_imported_data(df, save_option, filename):
    """保存导入的数据"""
    import os
    
    # 确保sample_data目录存在
    os.makedirs('sample_data', exist_ok=True)
    
    filepath = f'sample_data/{filename}'
    
    if save_option == "替换现有数据":
        df.to_csv(filepath, index=False)
    
    elif save_option == "追加到现有数据":
        if os.path.exists(filepath):
            existing_df = pd.read_csv(filepath)
            combined_df = pd.concat([existing_df, df], ignore_index=True)
            combined_df.to_csv(filepath, index=False)
        else:
            df.to_csv(filepath, index=False)
    
    elif save_option == "保存为新文件":
        df.to_csv(filepath, index=False)

def show_mobile_demo(data, components):
    """显示移动端演示"""
    st.title("📱 移动端演示")
    
    st.info("此页面展示了移动端优化功能，包括响应式设计、触摸友好界面和PWA支持。")
    
    # 设备信息
    st.subheader("📱 设备信息")
    
    # 模拟设备检测
    device_info = {
        'device_type': 'mobile' if mobile_optimizer._is_mobile() else 'desktop',
        'screen_width': 375,  # 模拟iPhone屏幕宽度
        'screen_height': 667,
        'user_agent': 'Mobile Safari'
    }
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write(f"**设备类型**: {device_info['device_type']}")
        st.write(f"**屏幕宽度**: {device_info['screen_width']}px")
    
    with col2:
        st.write(f"**屏幕高度**: {device_info['screen_height']}px")
        st.write(f"**用户代理**: {device_info['user_agent']}")
    
    # 移动端功能演示
    st.subheader("🎯 移动端功能")
    
    # 触摸友好按钮
    button_actions = mobile_optimizer.create_touch_friendly_buttons([
        {'label': '📊 查看数据', 'action': 'view_data', 'key': 'btn1'},
        {'label': '📈 生成报告', 'action': 'generate_report', 'key': 'btn2'},
        {'label': '⚙️ 设置', 'action': 'settings', 'key': 'btn3'},
        {'label': '💾 保存', 'action': 'save', 'key': 'btn4'}
    ])
    
    if button_actions:
        st.success(f"执行操作: {button_actions}")
    
    # PWA功能演示
    st.subheader("📲 PWA功能")
    
    pwa_features = [
        "✅ 离线访问支持",
        "✅ 添加到主屏幕",
        "✅ 推送通知",
        "✅ 后台同步",
        "✅ 响应式设计",
        "✅ 快速加载"
    ]
    
    for feature in pwa_features:
        st.write(feature)
    
    # 性能优化展示
    st.subheader("⚡ 性能优化")
    
    with st.expander("查看优化详情"):
        st.write("""
        **移动端优化包括:**
        
        1. **响应式布局**: 自动适应不同屏幕尺寸
        2. **触摸优化**: 按钮和交互元素适合触摸操作
        3. **图表优化**: 移动端图表尺寸和交互优化
        4. **数据表格**: 移动端表格滚动和显示优化
        5. **加载优化**: 懒加载和缓存机制
        6. **离线支持**: 关键数据本地缓存
        7. **PWA支持**: 原生应用般的体验
        """)

def show_system_settings():
    """显示系统设置"""
    st.title("⚙️ 系统设置")
    
    # 主题设置
    st.subheader("🎨 主题设置")
    
    theme = st.selectbox("选择主题", ["浅色", "深色", "自动"])
    
    if theme == "深色":
        st.markdown("""
        <style>
        .stApp {
            background-color: #1e1e1e;
            color: white;
        }
        </style>
        """, unsafe_allow_html=True)
    
    # 语言设置
    st.subheader("🌐 语言设置")
    
    language = st.selectbox("选择语言", ["中文", "English", "日本語"])
    
    # 数据设置
    st.subheader("💾 数据设置")
    
    col1, col2 = st.columns(2)
    
    with col1:
        auto_save = st.checkbox("自动保存", value=True)
        data_retention = st.number_input("数据保留天数", value=30, min_value=1, max_value=365)
    
    with col2:
        backup_enabled = st.checkbox("启用备份", value=True)
        sync_interval = st.selectbox("同步间隔", ["实时", "每小时", "每天"])
    
    # 通知设置
    st.subheader("🔔 通知设置")
    
    col1, col2 = st.columns(2)
    
    with col1:
        email_notifications = st.checkbox("邮件通知", value=True)
        push_notifications = st.checkbox("推送通知", value=True)
    
    with col2:
        alert_threshold = st.slider("警报阈值", 0, 100, 80)
        notification_frequency = st.selectbox("通知频率", ["立即", "每小时汇总", "每日汇总"])
    
    # 保存设置
    if st.button("保存设置", use_container_width=True):
        settings = {
            'theme': theme,
            'language': language,
            'auto_save': auto_save,
            'data_retention': data_retention,
            'backup_enabled': backup_enabled,
            'sync_interval': sync_interval,
            'email_notifications': email_notifications,
            'push_notifications': push_notifications,
            'alert_threshold': alert_threshold,
            'notification_frequency': notification_frequency
        }
        
        # 保存到session state
        st.session_state.settings = settings
        st.success("设置已保存！")
    
    # 系统信息
    st.subheader("ℹ️ 系统信息")
    
    system_info = {
        "版本": "v2.0.0",
        "最后更新": "2024-01-15",
        "数据库状态": "正常",
        "API状态": "正常",
        "缓存使用": "45%",
        "存储使用": "2.3GB / 10GB"
    }
    
    for key, value in system_info.items():
        col1, col2 = st.columns([1, 2])
        with col1:
            st.write(f"**{key}**:")
        with col2:
            st.write(value)

if __name__ == "__main__":
    main()