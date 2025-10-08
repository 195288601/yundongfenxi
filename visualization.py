import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import streamlit as st

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

class SportsVisualizer:
    """运动数据可视化类"""
    
    def __init__(self):
        self.color_palette = px.colors.qualitative.Set3
        
    def plot_basic_statistics(self, stats_dict: dict) -> go.Figure:
        """
        绘制基础统计图表
        
        Args:
            stats_dict: 统计信息字典
            
        Returns:
            go.Figure: Plotly图表对象
        """
        if not stats_dict:
            return go.Figure()
        
        metrics = list(stats_dict.keys())
        means = [stats_dict[metric]['mean'] for metric in metrics]
        stds = [stats_dict[metric]['std'] for metric in metrics]
        
        fig = go.Figure()
        
        # 添加均值柱状图
        fig.add_trace(go.Bar(
            x=metrics,
            y=means,
            error_y=dict(type='data', array=stds),
            name='均值 ± 标准差',
            marker_color='lightblue'
        ))
        
        fig.update_layout(
            title='各指标基础统计',
            xaxis_title='指标',
            yaxis_title='数值',
            template='plotly_white'
        )
        
        return fig
    
    def plot_distribution(self, df: pd.DataFrame, column: str) -> go.Figure:
        """
        绘制数据分布图
        
        Args:
            df: 数据框
            column: 列名
            
        Returns:
            go.Figure: Plotly图表对象
        """
        if column not in df.columns:
            return go.Figure()
        
        fig = go.Figure()
        
        # 添加直方图
        fig.add_trace(go.Histogram(
            x=df[column],
            nbinsx=30,
            name='分布',
            opacity=0.7,
            marker_color='lightblue'
        ))
        
        # 添加统计信息
        mean_val = df[column].mean()
        median_val = df[column].median()
        
        fig.add_vline(x=mean_val, line_dash="dash", line_color="red", 
                     annotation_text=f"均值: {mean_val:.2f}")
        fig.add_vline(x=median_val, line_dash="dash", line_color="green", 
                     annotation_text=f"中位数: {median_val:.2f}")
        
        fig.update_layout(
            title=f'{column} 分布图',
            xaxis_title=column,
            yaxis_title='频次',
            template='plotly_white'
        )
        
        return fig
    
    def plot_correlation_heatmap(self, correlation_matrix: pd.DataFrame) -> go.Figure:
        """
        绘制相关性热力图
        
        Args:
            correlation_matrix: 相关性矩阵
            
        Returns:
            go.Figure: Plotly图表对象
        """
        if correlation_matrix.empty:
            return go.Figure()
        
        fig = go.Figure(data=go.Heatmap(
            z=correlation_matrix.values,
            x=correlation_matrix.columns,
            y=correlation_matrix.columns,
            colorscale='RdBu',
            zmid=0,
            text=correlation_matrix.round(2).values,
            texttemplate="%{text}",
            textfont={"size": 10},
            hoverongaps=False
        ))
        
        fig.update_layout(
            title='指标相关性热力图',
            template='plotly_white',
            width=600,
            height=500
        )
        
        return fig
    
    def plot_time_series(self, df: pd.DataFrame, metric: str, athlete_id: str = None) -> go.Figure:
        """
        绘制时间序列图
        
        Args:
            df: 数据框
            metric: 指标名称
            athlete_id: 运动员ID（可选）
            
        Returns:
            go.Figure: Plotly图表对象
        """
        if 'timestamp' not in df.columns or metric not in df.columns:
            return go.Figure()
        
        fig = go.Figure()
        
        if athlete_id and 'athlete_id' in df.columns:
            # 单个运动员的时间序列
            athlete_data = df[df['athlete_id'] == athlete_id].sort_values('timestamp')
            fig.add_trace(go.Scatter(
                x=athlete_data['timestamp'],
                y=athlete_data[metric],
                mode='lines+markers',
                name=f'{athlete_id} - {metric}',
                line=dict(width=2)
            ))
        else:
            # 所有运动员的时间序列
            if 'athlete_id' in df.columns:
                for i, athlete in enumerate(df['athlete_id'].unique()):
                    athlete_data = df[df['athlete_id'] == athlete].sort_values('timestamp')
                    fig.add_trace(go.Scatter(
                        x=athlete_data['timestamp'],
                        y=athlete_data[metric],
                        mode='lines',
                        name=f'{athlete}',
                        line=dict(color=self.color_palette[i % len(self.color_palette)])
                    ))
            else:
                # 没有运动员ID，绘制整体趋势
                df_sorted = df.sort_values('timestamp')
                fig.add_trace(go.Scatter(
                    x=df_sorted['timestamp'],
                    y=df_sorted[metric],
                    mode='lines+markers',
                    name=metric,
                    line=dict(width=2)
                ))
        
        fig.update_layout(
            title=f'{metric} 时间序列',
            xaxis_title='时间',
            yaxis_title=metric,
            template='plotly_white',
            hovermode='x unified'
        )
        
        return fig
    
    def plot_radar_chart(self, df: pd.DataFrame, athlete_ids: list = None) -> go.Figure:
        """
        绘制雷达图
        
        Args:
            df: 数据框
            athlete_ids: 运动员ID列表
            
        Returns:
            go.Figure: Plotly图表对象
        """
        if 'athlete_id' not in df.columns:
            return go.Figure()
        
        metrics = ['speed', 'heart_rate', 'power']
        available_metrics = [m for m in metrics if m in df.columns]
        
        if len(available_metrics) < 3:
            return go.Figure()
        
        fig = go.Figure()
        
        # 如果没有指定运动员，选择前5个
        if not athlete_ids:
            athlete_ids = df['athlete_id'].unique()[:5]
        
        for i, athlete_id in enumerate(athlete_ids):
            athlete_data = df[df['athlete_id'] == athlete_id]
            
            # 计算各指标的平均值并标准化到0-100
            values = []
            for metric in available_metrics:
                mean_val = athlete_data[metric].mean()
                # 标准化到0-100范围
                metric_min = df[metric].min()
                metric_max = df[metric].max()
                normalized_val = ((mean_val - metric_min) / (metric_max - metric_min)) * 100
                values.append(normalized_val)
            
            # 闭合雷达图
            values.append(values[0])
            metrics_closed = available_metrics + [available_metrics[0]]
            
            fig.add_trace(go.Scatterpolar(
                r=values,
                theta=metrics_closed,
                fill='toself',
                name=athlete_id,
                line_color=self.color_palette[i % len(self.color_palette)]
            ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )),
            showlegend=True,
            title='运动员表现雷达图',
            template='plotly_white'
        )
        
        return fig
    
    def plot_trajectory_heatmap(self, df: pd.DataFrame) -> go.Figure:
        """
        绘制运动轨迹热力图
        
        Args:
            df: 数据框
            
        Returns:
            go.Figure: Plotly图表对象
        """
        if 'x_position' not in df.columns or 'y_position' not in df.columns:
            return go.Figure()
        
        # 创建2D直方图
        fig = go.Figure(data=go.Histogram2d(
            x=df['x_position'],
            y=df['y_position'],
            colorscale='Viridis',
            nbinsx=20,
            nbinsy=20
        ))
        
        fig.update_layout(
            title='运动轨迹热力图',
            xaxis_title='X坐标',
            yaxis_title='Y坐标',
            template='plotly_white'
        )
        
        return fig
    
    def plot_athlete_comparison(self, comparison_df: pd.DataFrame) -> go.Figure:
        """
        绘制运动员对比图
        
        Args:
            comparison_df: 对比数据框
            
        Returns:
            go.Figure: Plotly图表对象
        """
        if comparison_df.empty:
            return go.Figure()
        
        # 获取可用的指标
        metrics = []
        for col in comparison_df.columns:
            if col[1] == 'mean' and col[0] in ['speed', 'heart_rate', 'power']:
                metrics.append(col[0])
        
        if not metrics:
            return go.Figure()
        
        fig = make_subplots(
            rows=1, cols=len(metrics),
            subplot_titles=[f'{metric} 平均值' for metric in metrics]
        )
        
        athletes = comparison_df.index.tolist()
        
        for i, metric in enumerate(metrics):
            values = comparison_df[(metric, 'mean')].values
            
            fig.add_trace(
                go.Bar(
                    x=athletes,
                    y=values,
                    name=metric,
                    showlegend=False,
                    marker_color=self.color_palette[i % len(self.color_palette)]
                ),
                row=1, col=i+1
            )
        
        fig.update_layout(
            title='运动员表现对比',
            template='plotly_white',
            height=400
        )
        
        return fig
    
    def plot_clustering_results(self, df: pd.DataFrame, clustering_result: dict) -> go.Figure:
        """
        绘制聚类结果
        
        Args:
            df: 数据框
            clustering_result: 聚类结果
            
        Returns:
            go.Figure: Plotly图表对象
        """
        if not clustering_result or 'clusters' not in clustering_result:
            return go.Figure()
        
        feature_columns = clustering_result['feature_columns']
        clusters = clustering_result['clusters']
        cluster_labels = clustering_result['cluster_labels']
        
        # 选择前两个特征进行可视化
        if len(feature_columns) >= 2:
            x_col, y_col = feature_columns[0], feature_columns[1]
            
            # 准备数据
            plot_df = df[feature_columns].dropna().copy()
            plot_df['cluster'] = clusters
            plot_df['cluster_label'] = [cluster_labels[c] for c in clusters]
            
            fig = px.scatter(
                plot_df, 
                x=x_col, 
                y=y_col,
                color='cluster_label',
                title='运动表现聚类分析',
                labels={x_col: x_col, y_col: y_col},
                template='plotly_white'
            )
            
            # 添加聚类中心
            centers_df = clustering_result['cluster_centers']
            if len(centers_df) > 0:
                fig.add_trace(go.Scatter(
                    x=centers_df[x_col],
                    y=centers_df[y_col],
                    mode='markers',
                    marker=dict(
                        size=15,
                        symbol='x',
                        color='red',
                        line=dict(width=2, color='black')
                    ),
                    name='聚类中心',
                    showlegend=True
                ))
            
            return fig
        
        return go.Figure()
    
    def plot_forecast(self, forecast_result: dict) -> go.Figure:
        """
        绘制预测结果
        
        Args:
            forecast_result: 预测结果
            
        Returns:
            go.Figure: Plotly图表对象
        """
        if 'error' in forecast_result or 'forecast' not in forecast_result:
            return go.Figure()
        
        forecast_df = forecast_result['forecast']
        metric = forecast_result['metric']
        
        fig = go.Figure()
        
        # 添加预测值
        fig.add_trace(go.Scatter(
            x=forecast_df['ds'],
            y=forecast_df['yhat'],
            mode='lines',
            name='预测值',
            line=dict(color='blue')
        ))
        
        # 添加置信区间
        fig.add_trace(go.Scatter(
            x=forecast_df['ds'],
            y=forecast_df['yhat_upper'],
            mode='lines',
            line=dict(width=0),
            showlegend=False,
            hoverinfo='skip'
        ))
        
        fig.add_trace(go.Scatter(
            x=forecast_df['ds'],
            y=forecast_df['yhat_lower'],
            mode='lines',
            line=dict(width=0),
            fill='tonexty',
            fillcolor='rgba(0,100,80,0.2)',
            name='置信区间',
            hoverinfo='skip'
        ))
        
        fig.update_layout(
            title=f'{metric} 趋势预测',
            xaxis_title='时间',
            yaxis_title=metric,
            template='plotly_white',
            hovermode='x unified'
        )
        
        return fig
    
    def create_performance_dashboard(self, df: pd.DataFrame, athlete_id: str) -> dict:
        """
        创建运动员表现仪表板
        
        Args:
            df: 数据框
            athlete_id: 运动员ID
            
        Returns:
            dict: 包含多个图表的字典
        """
        if 'athlete_id' not in df.columns:
            return {}
        
        athlete_data = df[df['athlete_id'] == athlete_id]
        if athlete_data.empty:
            return {}
        
        dashboard = {}
        
        # 时间序列图
        for metric in ['speed', 'heart_rate', 'power']:
            if metric in athlete_data.columns:
                dashboard[f'{metric}_timeseries'] = self.plot_time_series(
                    athlete_data, metric, athlete_id
                )
        
        # 分布图
        for metric in ['speed', 'heart_rate', 'power']:
            if metric in athlete_data.columns:
                dashboard[f'{metric}_distribution'] = self.plot_distribution(
                    athlete_data, metric
                )
        
        return dashboard