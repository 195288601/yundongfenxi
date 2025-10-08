"""
团队管理功能模块
提供多运动员对比、团队表现分析、教练仪表板等功能
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import json

class TeamManager:
    def __init__(self):
        self.team_data = {}
        self.athlete_profiles = {}
        
    def add_athlete(self, athlete_id, athlete_profile, performance_data):
        """添加运动员"""
        try:
            self.athlete_profiles[athlete_id] = athlete_profile
            self.team_data[athlete_id] = performance_data
            return f"成功添加运动员: {athlete_profile.get('name', athlete_id)}", None
        except Exception as e:
            return None, f"添加运动员失败: {str(e)}"
    
    def compare_athletes(self, athlete_ids, metrics=['速度', '心率', '功率']):
        """多运动员对比分析"""
        try:
            if len(athlete_ids) < 2:
                return None, "至少需要2名运动员进行对比"
            
            comparison_data = {}
            
            for athlete_id in athlete_ids:
                if athlete_id not in self.team_data:
                    continue
                
                data = self.team_data[athlete_id]
                profile = self.athlete_profiles.get(athlete_id, {})
                
                athlete_stats = {
                    'name': profile.get('name', athlete_id),
                    'age': profile.get('age', 'N/A'),
                    'position': profile.get('position', 'N/A')
                }
                
                # 计算各项指标
                for metric in metrics:
                    if metric in data.columns:
                        athlete_stats[f'{metric}_avg'] = data[metric].mean()
                        athlete_stats[f'{metric}_max'] = data[metric].max()
                        athlete_stats[f'{metric}_std'] = data[metric].std()
                
                # 综合表现评分
                athlete_stats['performance_score'] = self._calculate_performance_score(data)
                
                # 一致性评分
                athlete_stats['consistency_score'] = self._calculate_consistency_score(data)
                
                # 进步趋势
                athlete_stats['improvement_trend'] = self._calculate_improvement_trend(data)
                
                comparison_data[athlete_id] = athlete_stats
            
            # 生成对比图表
            comparison_charts = self._create_comparison_charts(comparison_data, metrics)
            
            # 排名分析
            rankings = self._generate_rankings(comparison_data)
            
            return {
                'comparison_data': comparison_data,
                'charts': comparison_charts,
                'rankings': rankings,
                'insights': self._generate_comparison_insights(comparison_data)
            }, None
            
        except Exception as e:
            return None, f"运动员对比分析失败: {str(e)}"
    
    def analyze_team_performance(self, team_metrics=['speed', 'endurance', 'power', 'consistency']):
        """团队整体表现分析"""
        try:
            if not self.team_data:
                return None, "没有团队数据"
            
            team_analysis = {
                'team_size': len(self.team_data),
                'analysis_date': datetime.now().strftime('%Y-%m-%d'),
                'metrics': {}
            }
            
            # 团队统计指标
            all_speeds = []
            all_heart_rates = []
            all_powers = []
            performance_scores = []
            
            for athlete_id, data in self.team_data.items():
                # 使用兼容的列名
                speed_col = 'speed' if 'speed' in data.columns else '速度'
                hr_col = 'heart_rate' if 'heart_rate' in data.columns else '心率'
                power_col = 'power' if 'power' in data.columns else '功率'
                
                if speed_col in data.columns:
                    all_speeds.extend(data[speed_col].dropna().tolist())
                if hr_col in data.columns:
                    all_heart_rates.extend(data[hr_col].dropna().tolist())
                if power_col in data.columns:
                    all_powers.extend(data[power_col].dropna().tolist())
                
                performance_scores.append(self._calculate_performance_score(data))
            
            # 团队指标计算
            if all_speeds:
                team_analysis['metrics']['speed'] = {
                    'team_avg': np.mean(all_speeds),
                    'team_std': np.std(all_speeds),
                    'top_10_percent': np.percentile(all_speeds, 90),
                    'bottom_10_percent': np.percentile(all_speeds, 10)
                }
            
            if all_heart_rates:
                team_analysis['metrics']['heart_rate'] = {
                    'team_avg': np.mean(all_heart_rates),
                    'team_std': np.std(all_heart_rates),
                    'max_effort_threshold': np.percentile(all_heart_rates, 95)
                }
            
            if all_powers:
                team_analysis['metrics']['power'] = {
                    'team_avg': np.mean(all_powers),
                    'team_std': np.std(all_powers),
                    'peak_power': np.max(all_powers)
                }
            
            # 团队表现分布
            team_analysis['performance_distribution'] = self._analyze_performance_distribution(performance_scores)
            
            # 团队强弱项分析
            team_analysis['strengths_weaknesses'] = self._analyze_team_strengths_weaknesses()
            
            # 团队发展建议
            team_analysis['development_recommendations'] = self._generate_team_development_recommendations(team_analysis)
            
            # 生成团队图表
            team_analysis['charts'] = self._create_team_charts(team_analysis)
            
            return team_analysis, None
            
        except Exception as e:
            return None, f"团队表现分析失败: {str(e)}"
    
    def create_coach_dashboard(self):
        """创建教练仪表板"""
        try:
            dashboard_data = {
                'overview': self._create_team_overview(),
                'performance_trends': self._analyze_performance_trends(),
                'individual_alerts': self._generate_individual_alerts(),
                'training_load_analysis': self._analyze_training_loads(),
                'injury_risk_assessment': self._assess_team_injury_risks(),
                'recommendations': self._generate_coach_recommendations()
            }
            
            return dashboard_data, None
            
        except Exception as e:
            return None, f"教练仪表板创建失败: {str(e)}"
    
    def generate_team_report(self, report_type='weekly', date_range=None):
        """生成团队报告"""
        try:
            report = {
                'report_type': report_type,
                'generation_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'team_summary': self._create_team_summary(),
                'individual_summaries': self._create_individual_summaries(),
                'key_insights': self._extract_key_insights(),
                'action_items': self._generate_action_items(),
                'next_period_focus': self._suggest_next_period_focus()
            }
            
            return report, None
            
        except Exception as e:
            return None, f"团队报告生成失败: {str(e)}"
    
    def track_team_goals(self, team_goals):
        """跟踪团队目标"""
        try:
            goal_tracking = {}
            
            for goal_id, goal_info in team_goals.items():
                goal_type = goal_info.get('type', 'performance')
                target_value = goal_info.get('target', 0)
                metric = goal_info.get('metric', '速度')
                
                # 计算当前进度
                current_progress = self._calculate_goal_progress(goal_type, metric, target_value)
                
                goal_tracking[goal_id] = {
                    'goal_info': goal_info,
                    'current_progress': current_progress,
                    'completion_percentage': (current_progress / target_value * 100) if target_value > 0 else 0,
                    'status': self._determine_goal_status(current_progress, target_value),
                    'recommendations': self._generate_goal_recommendations(goal_info, current_progress)
                }
            
            return goal_tracking, None
            
        except Exception as e:
            return None, f"团队目标跟踪失败: {str(e)}"
    
    def _calculate_performance_score(self, data):
        """计算表现评分"""
        score = 0
        factors = 0
        
        speed_col = 'speed' if 'speed' in data.columns else '速度'
        hr_col = 'heart_rate' if 'heart_rate' in data.columns else '心率'
        power_col = 'power' if 'power' in data.columns else '功率'
        
        if speed_col in data.columns:
            speed_score = (data[speed_col].mean() / 20) * 100  # 假设20为满分速度
            score += min(100, speed_score)
            factors += 1
        
        if hr_col in data.columns:
            # 心率效率评分（心率变异性越小越好）
            hr_efficiency = 100 - (data[hr_col].std() / data[hr_col].mean() * 100)
            score += max(0, hr_efficiency)
            factors += 1
        
        if power_col in data.columns:
            power_score = (data[power_col].mean() / 300) * 100  # 假设300为满分功率
            score += min(100, power_score)
            factors += 1
        
        return score / factors if factors > 0 else 0
    
    def _calculate_consistency_score(self, data):
        """计算一致性评分"""
        consistency_scores = []
        
        for column in ['速度', '心率', '功率']:
            if column in data.columns:
                cv = data[column].std() / data[column].mean()  # 变异系数
                consistency = max(0, 100 - cv * 100)  # 变异系数越小，一致性越高
                consistency_scores.append(consistency)
        
        return np.mean(consistency_scores) if consistency_scores else 0
    
    def _calculate_improvement_trend(self, data):
        """计算进步趋势"""
        speed_col = 'speed' if 'speed' in data.columns else '速度'
        if speed_col not in data.columns or len(data) < 10:
            return 0
        
        # 使用线性回归计算趋势
        x = np.arange(len(data))
        y = data[speed_col].values
        
        # 计算斜率
        slope = np.polyfit(x, y, 1)[0]
        
        # 转换为进步百分比
        improvement_percentage = (slope / np.mean(y)) * 100 * len(data)
        
        return improvement_percentage
    
    def _create_comparison_charts(self, comparison_data, metrics):
        """创建对比图表"""
        charts = {}
        
        # 雷达图对比
        athletes = list(comparison_data.keys())
        athlete_names = [comparison_data[aid]['name'] for aid in athletes]
        
        fig_radar = go.Figure()
        
        for athlete_id in athletes:
            athlete_data = comparison_data[athlete_id]
            values = []
            labels = []
            
            for metric in metrics:
                avg_key = f'{metric}_avg'
                if avg_key in athlete_data:
                    values.append(athlete_data[avg_key])
                    labels.append(f'{metric}平均值')
            
            # 添加表现评分和一致性评分
            values.extend([
                athlete_data.get('performance_score', 0),
                athlete_data.get('consistency_score', 0)
            ])
            labels.extend(['表现评分', '一致性评分'])
            
            fig_radar.add_trace(go.Scatterpolar(
                r=values,
                theta=labels,
                fill='toself',
                name=athlete_data['name']
            ))
        
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, max([max(comparison_data[aid].get('performance_score', 0), 
                                      comparison_data[aid].get('consistency_score', 0)) 
                                  for aid in athletes] + [100])]
                )),
            showlegend=True,
            title="运动员综合对比雷达图"
        )
        
        charts['radar_comparison'] = fig_radar
        
        # 柱状图对比
        fig_bar = make_subplots(
            rows=2, cols=2,
            subplot_titles=('平均速度', '最大功率', '表现评分', '一致性评分')
        )
        
        # 添加各项指标的柱状图
        for i, (metric, title) in enumerate([('速度_avg', '平均速度'), ('功率_max', '最大功率'), 
                                           ('performance_score', '表现评分'), ('consistency_score', '一致性评分')]):
            row = i // 2 + 1
            col = i % 2 + 1
            
            values = [comparison_data[aid].get(metric, 0) for aid in athletes]
            
            fig_bar.add_trace(
                go.Bar(x=athlete_names, y=values, name=title, showlegend=False),
                row=row, col=col
            )
        
        fig_bar.update_layout(height=600, title_text="运动员各项指标对比")
        charts['bar_comparison'] = fig_bar
        
        return charts
    
    def _generate_rankings(self, comparison_data):
        """生成排名"""
        rankings = {}
        
        # 按不同指标排名
        metrics_to_rank = ['performance_score', 'consistency_score', 'improvement_trend']
        
        for metric in metrics_to_rank:
            sorted_athletes = sorted(
                comparison_data.items(),
                key=lambda x: x[1].get(metric, 0),
                reverse=True
            )
            
            rankings[metric] = [
                {
                    'rank': i + 1,
                    'athlete_id': athlete_id,
                    'name': data['name'],
                    'value': data.get(metric, 0)
                }
                for i, (athlete_id, data) in enumerate(sorted_athletes)
            ]
        
        return rankings
    
    def _generate_comparison_insights(self, comparison_data):
        """生成对比洞察"""
        insights = []
        
        # 找出表现最好和最差的运动员
        performance_scores = [(aid, data.get('performance_score', 0)) 
                             for aid, data in comparison_data.items()]
        
        best_performer = max(performance_scores, key=lambda x: x[1])
        worst_performer = min(performance_scores, key=lambda x: x[1])
        
        best_name = comparison_data[best_performer[0]]['name']
        worst_name = comparison_data[worst_performer[0]]['name']
        
        insights.append(f"表现最佳: {best_name} (评分: {best_performer[1]:.1f})")
        insights.append(f"需要提升: {worst_name} (评分: {worst_performer[1]:.1f})")
        
        # 一致性分析
        consistency_scores = [(aid, data.get('consistency_score', 0)) 
                             for aid, data in comparison_data.items()]
        
        most_consistent = max(consistency_scores, key=lambda x: x[1])
        most_consistent_name = comparison_data[most_consistent[0]]['name']
        
        insights.append(f"最稳定运动员: {most_consistent_name} (一致性: {most_consistent[1]:.1f})")
        
        # 进步趋势分析
        improvement_trends = [(aid, data.get('improvement_trend', 0)) 
                             for aid, data in comparison_data.items()]
        
        most_improved = max(improvement_trends, key=lambda x: x[1])
        if most_improved[1] > 0:
            most_improved_name = comparison_data[most_improved[0]]['name']
            insights.append(f"进步最快: {most_improved_name} (进步率: {most_improved[1]:.1f}%)")
        
        return insights
    
    def _analyze_performance_distribution(self, performance_scores):
        """分析表现分布"""
        if not performance_scores:
            return {}
        
        scores_array = np.array(performance_scores)
        
        return {
            'mean': np.mean(scores_array),
            'std': np.std(scores_array),
            'min': np.min(scores_array),
            'max': np.max(scores_array),
            'q25': np.percentile(scores_array, 25),
            'q50': np.percentile(scores_array, 50),
            'q75': np.percentile(scores_array, 75),
            'high_performers': len(scores_array[scores_array > 80]),
            'low_performers': len(scores_array[scores_array < 60])
        }
    
    def _analyze_team_strengths_weaknesses(self):
        """分析团队强弱项"""
        strengths = []
        weaknesses = []
        
        # 分析各项指标的团队平均水平
        all_metrics = {}
        
        for athlete_id, data in self.team_data.items():
            for column in ['速度', '心率', '功率']:
                if column in data.columns:
                    if column not in all_metrics:
                        all_metrics[column] = []
                    all_metrics[column].extend(data[column].dropna().tolist())
        
        # 基于假设的基准值判断强弱项
        benchmarks = {'速度': 15, '心率': 150, '功率': 250}
        
        for metric, values in all_metrics.items():
            avg_value = np.mean(values)
            benchmark = benchmarks.get(metric, 0)
            
            if avg_value > benchmark * 1.1:  # 超过基准10%
                strengths.append(f"{metric}: 团队平均{avg_value:.1f}，超过基准")
            elif avg_value < benchmark * 0.9:  # 低于基准10%
                weaknesses.append(f"{metric}: 团队平均{avg_value:.1f}，低于基准")
        
        return {'strengths': strengths, 'weaknesses': weaknesses}
    
    def _generate_team_development_recommendations(self, team_analysis):
        """生成团队发展建议"""
        recommendations = []
        
        # 基于表现分布的建议
        perf_dist = team_analysis.get('performance_distribution', {})
        
        if perf_dist.get('low_performers', 0) > len(self.team_data) * 0.3:
            recommendations.append("30%以上运动员表现低于60分，建议加强基础训练")
        
        if perf_dist.get('std', 0) > 20:
            recommendations.append("团队表现差异较大，建议个性化训练方案")
        
        # 基于强弱项的建议
        strengths_weaknesses = team_analysis.get('strengths_weaknesses', {})
        
        for weakness in strengths_weaknesses.get('weaknesses', []):
            if '速度' in weakness:
                recommendations.append("团队速度有待提升，建议增加速度训练")
            elif '功率' in weakness:
                recommendations.append("团队功率输出不足，建议加强力量训练")
            elif '心率' in weakness:
                recommendations.append("心率控制需要改善，建议有氧训练")
        
        if not recommendations:
            recommendations.append("团队整体表现良好，继续保持当前训练计划")
        
        return recommendations
    
    def _create_team_charts(self, team_analysis):
        """创建团队图表"""
        charts = {}
        
        # 表现分布直方图
        performance_scores = [self._calculate_performance_score(data) 
                             for data in self.team_data.values()]
        
        fig_hist = px.histogram(
            x=performance_scores,
            nbins=10,
            title="团队表现分布",
            labels={'x': '表现评分', 'y': '人数'}
        )
        charts['performance_distribution'] = fig_hist
        
        # 团队指标对比
        metrics_data = team_analysis.get('metrics', {})
        
        if metrics_data:
            metric_names = []
            metric_values = []
            
            for metric, data in metrics_data.items():
                if 'team_avg' in data:
                    metric_names.append(metric)
                    metric_values.append(data['team_avg'])
            
            fig_metrics = go.Figure(data=[
                go.Bar(x=metric_names, y=metric_values)
            ])
            fig_metrics.update_layout(title="团队各项指标平均值")
            charts['team_metrics'] = fig_metrics
        
        return charts
    
    def _create_team_overview(self):
        """创建团队概览"""
        return {
            'total_athletes': len(self.team_data),
            'active_athletes': len([aid for aid, data in self.team_data.items() if len(data) > 0]),
            'avg_team_performance': np.mean([self._calculate_performance_score(data) 
                                           for data in self.team_data.values()]),
            'last_update': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    
    def _analyze_performance_trends(self):
        """分析表现趋势"""
        trends = {}
        
        for athlete_id, data in self.team_data.items():
            athlete_name = self.athlete_profiles.get(athlete_id, {}).get('name', athlete_id)
            trend = self._calculate_improvement_trend(data)
            
            trends[athlete_id] = {
                'name': athlete_name,
                'trend': trend,
                'status': 'improving' if trend > 2 else 'declining' if trend < -2 else 'stable'
            }
        
        return trends
    
    def _generate_individual_alerts(self):
        """生成个人警报"""
        alerts = []
        
        for athlete_id, data in self.team_data.items():
            athlete_name = self.athlete_profiles.get(athlete_id, {}).get('name', athlete_id)
            
            # 表现下降警报
            trend = self._calculate_improvement_trend(data)
            if trend < -5:
                alerts.append({
                    'athlete': athlete_name,
                    'type': 'performance_decline',
                    'message': f'{athlete_name}表现下降{abs(trend):.1f}%',
                    'severity': 'high'
                })
            
            # 一致性警报
            consistency = self._calculate_consistency_score(data)
            if consistency < 60:
                alerts.append({
                    'athlete': athlete_name,
                    'type': 'consistency_issue',
                    'message': f'{athlete_name}表现不稳定，一致性评分{consistency:.1f}',
                    'severity': 'medium'
                })
        
        return alerts
    
    def _analyze_training_loads(self):
        """分析训练负荷"""
        loads = {}
        
        for athlete_id, data in self.team_data.items():
            athlete_name = self.athlete_profiles.get(athlete_id, {}).get('name', athlete_id)
            
            # 计算训练负荷指标
            if '心率' in data.columns:
                avg_hr = data['心率'].mean()
                high_intensity_time = len(data[data['心率'] > 170]) / len(data) * 100
                
                loads[athlete_id] = {
                    'name': athlete_name,
                    'avg_heart_rate': avg_hr,
                    'high_intensity_percentage': high_intensity_time,
                    'load_status': 'high' if high_intensity_time > 30 else 'moderate' if high_intensity_time > 15 else 'low'
                }
        
        return loads
    
    def _assess_team_injury_risks(self):
        """评估团队损伤风险"""
        risk_assessment = {}
        
        for athlete_id, data in self.team_data.items():
            athlete_name = self.athlete_profiles.get(athlete_id, {}).get('name', athlete_id)
            
            # 简化的损伤风险评估
            risk_factors = 0
            
            # 高强度训练比例
            if '心率' in data.columns:
                high_intensity_ratio = len(data[data['心率'] > 180]) / len(data)
                if high_intensity_ratio > 0.3:
                    risk_factors += 1
            
            # 表现下降
            trend = self._calculate_improvement_trend(data)
            if trend < -5:
                risk_factors += 1
            
            # 一致性差
            consistency = self._calculate_consistency_score(data)
            if consistency < 50:
                risk_factors += 1
            
            risk_level = 'high' if risk_factors >= 2 else 'medium' if risk_factors == 1 else 'low'
            
            risk_assessment[athlete_id] = {
                'name': athlete_name,
                'risk_factors': risk_factors,
                'risk_level': risk_level
            }
        
        return risk_assessment
    
    def _generate_coach_recommendations(self):
        """生成教练建议"""
        recommendations = []
        
        # 基于团队分析生成建议
        team_performance = np.mean([self._calculate_performance_score(data) 
                                   for data in self.team_data.values()])
        
        if team_performance < 70:
            recommendations.append("团队整体表现需要提升，建议调整训练计划")
        
        # 基于个人警报生成建议
        alerts = self._generate_individual_alerts()
        high_risk_athletes = [alert['athlete'] for alert in alerts if alert['severity'] == 'high']
        
        if high_risk_athletes:
            recommendations.append(f"重点关注运动员: {', '.join(high_risk_athletes)}")
        
        # 基于训练负荷生成建议
        loads = self._analyze_training_loads()
        high_load_athletes = [data['name'] for data in loads.values() if data['load_status'] == 'high']
        
        if high_load_athletes:
            recommendations.append(f"训练负荷过高的运动员需要调整: {', '.join(high_load_athletes)}")
        
        return recommendations
    
    def _create_team_summary(self):
        """创建团队摘要"""
        return {
            'team_size': len(self.team_data),
            'avg_performance': np.mean([self._calculate_performance_score(data) 
                                      for data in self.team_data.values()]),
            'top_performers': self._get_top_performers(3),
            'improvement_needed': self._get_improvement_needed(3)
        }
    
    def _create_individual_summaries(self):
        """创建个人摘要"""
        summaries = {}
        
        for athlete_id, data in self.team_data.items():
            athlete_name = self.athlete_profiles.get(athlete_id, {}).get('name', athlete_id)
            
            summaries[athlete_id] = {
                'name': athlete_name,
                'performance_score': self._calculate_performance_score(data),
                'consistency_score': self._calculate_consistency_score(data),
                'improvement_trend': self._calculate_improvement_trend(data),
                'key_metrics': self._extract_key_metrics(data)
            }
        
        return summaries
    
    def _extract_key_insights(self):
        """提取关键洞察"""
        insights = []
        
        # 团队表现洞察
        performance_scores = [self._calculate_performance_score(data) 
                             for data in self.team_data.values()]
        
        avg_performance = np.mean(performance_scores)
        performance_std = np.std(performance_scores)
        
        insights.append(f"团队平均表现: {avg_performance:.1f}分")
        
        if performance_std > 15:
            insights.append("团队表现差异较大，需要个性化训练")
        
        # 进步趋势洞察
        improvement_trends = [self._calculate_improvement_trend(data) 
                             for data in self.team_data.values()]
        
        improving_count = len([t for t in improvement_trends if t > 2])
        declining_count = len([t for t in improvement_trends if t < -2])
        
        insights.append(f"进步中的运动员: {improving_count}人")
        insights.append(f"表现下降的运动员: {declining_count}人")
        
        return insights
    
    def _generate_action_items(self):
        """生成行动项目"""
        actions = []
        
        # 基于警报生成行动项目
        alerts = self._generate_individual_alerts()
        
        for alert in alerts:
            if alert['severity'] == 'high':
                actions.append(f"紧急: 与{alert['athlete']}讨论训练调整")
            elif alert['severity'] == 'medium':
                actions.append(f"关注: 监控{alert['athlete']}的表现变化")
        
        # 基于团队分析生成行动项目
        team_analysis, _ = self.analyze_team_performance()
        if team_analysis:
            for rec in team_analysis.get('development_recommendations', []):
                actions.append(f"团队改进: {rec}")
        
        return actions
    
    def _suggest_next_period_focus(self):
        """建议下期重点"""
        focus_areas = []
        
        # 基于团队弱项确定重点
        team_analysis, _ = self.analyze_team_performance()
        if team_analysis:
            weaknesses = team_analysis.get('strengths_weaknesses', {}).get('weaknesses', [])
            
            for weakness in weaknesses:
                if '速度' in weakness:
                    focus_areas.append("速度训练强化")
                elif '功率' in weakness:
                    focus_areas.append("力量训练提升")
                elif '心率' in weakness:
                    focus_areas.append("有氧能力改善")
        
        # 基于个人需求确定重点
        low_performers = self._get_improvement_needed(5)
        if len(low_performers) > len(self.team_data) * 0.3:
            focus_areas.append("基础能力提升")
        
        if not focus_areas:
            focus_areas.append("保持当前训练水平，细化技术动作")
        
        return focus_areas
    
    def _get_top_performers(self, count):
        """获取表现最佳的运动员"""
        performance_data = [(aid, self._calculate_performance_score(data), 
                           self.athlete_profiles.get(aid, {}).get('name', aid))
                          for aid, data in self.team_data.items()]
        
        top_performers = sorted(performance_data, key=lambda x: x[1], reverse=True)[:count]
        
        return [{'name': name, 'score': score} for _, score, name in top_performers]
    
    def _get_improvement_needed(self, count):
        """获取需要改进的运动员"""
        performance_data = [(aid, self._calculate_performance_score(data), 
                           self.athlete_profiles.get(aid, {}).get('name', aid))
                          for aid, data in self.team_data.items()]
        
        low_performers = sorted(performance_data, key=lambda x: x[1])[:count]
        
        return [{'name': name, 'score': score} for _, score, name in low_performers]
    
    def _extract_key_metrics(self, data):
        """提取关键指标"""
        metrics = {}
        
        for column in ['速度', '心率', '功率']:
            if column in data.columns:
                metrics[f'{column}_avg'] = data[column].mean()
                metrics[f'{column}_max'] = data[column].max()
        
        return metrics
    
    def create_team_ranking(self, data):
        """创建团队排名"""
        try:
            if data.empty:
                return []
            
            # 获取所有运动员
            athletes = data['athlete_id'].unique()
            ranking_data = []
            
            for athlete_id in athletes:
                athlete_data = data[data['athlete_id'] == athlete_id]
                
                # 计算综合评分
                score = self._calculate_performance_score(athlete_data)
                
                ranking_data.append({
                    'athlete_id': athlete_id,
                    'score': score
                })
            
            # 按评分排序
            ranking_data.sort(key=lambda x: x['score'], reverse=True)
            
            return ranking_data
            
        except Exception as e:
            return []

    def _calculate_goal_progress(self, goal_type, metric, target_value):
        """计算目标进度"""
        if goal_type == 'team_average':
            # 计算团队平均值
            all_values = []
            for data in self.team_data.values():
                if metric in data.columns:
                    all_values.extend(data[metric].dropna().tolist())
            
            return np.mean(all_values) if all_values else 0
        
        elif goal_type == 'individual_best':
            # 计算个人最佳
            best_values = []
            for data in self.team_data.values():
                if metric in data.columns:
                    best_values.append(data[metric].max())
            
            return max(best_values) if best_values else 0
        
        return 0
    
    def _determine_goal_status(self, current_progress, target_value):
        """确定目标状态"""
        if target_value == 0:
            return 'undefined'
        
        completion_rate = current_progress / target_value
        
        if completion_rate >= 1.0:
            return 'achieved'
        elif completion_rate >= 0.8:
            return 'on_track'
        elif completion_rate >= 0.5:
            return 'behind'
        else:
            return 'far_behind'
    
    def _generate_goal_recommendations(self, goal_info, current_progress):
        """生成目标建议"""
        target_value = goal_info.get('target', 0)
        completion_rate = current_progress / target_value if target_value > 0 else 0
        
        if completion_rate >= 1.0:
            return ["目标已达成，可以设定更高目标"]
        elif completion_rate >= 0.8:
            return ["目标进展良好，继续保持"]
        elif completion_rate >= 0.5:
            return ["需要加强训练强度", "调整训练计划"]
        else:
            return ["目标进展缓慢，需要重新评估", "考虑降低目标或延长时间"]