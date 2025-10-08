"""
运动生物力学分析模块
提供运动技术分析、动作效率评估、损伤风险预测等功能
"""

import pandas as pd
import numpy as np
from scipy import signal
from scipy.stats import pearsonr
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import warnings
warnings.filterwarnings('ignore')

class BiomechanicsAnalyzer:
    def __init__(self):
        self.scaler = StandardScaler()
        
    def analyze_movement_efficiency(self, data):
        """分析运动效率"""
        try:
            if len(data) < 10:
                return None, "数据不足，无法分析运动效率"
            
            # 计算运动效率指标
            efficiency_metrics = {}
            
            # 速度-功率效率
            if 'speed' in data.columns and 'power' in data.columns:
                # 过滤有效数据
                valid_mask = (data['speed'] > 0) & (data['power'] > 0)
                if valid_mask.sum() > 0:
                    speed_power_ratio = data.loc[valid_mask, 'speed'] / data.loc[valid_mask, 'power']
                    efficiency_metrics['速度功率比'] = {
                        'mean': speed_power_ratio.mean(),
                        'std': speed_power_ratio.std(),
                        'efficiency_score': self._calculate_efficiency_score(speed_power_ratio)
                    }
            
            # 心率效率
            if 'heart_rate' in data.columns and 'speed' in data.columns:
                valid_mask = (data['heart_rate'] > 60) & (data['speed'] > 0)  # 心率应大于60
                if valid_mask.sum() > 0:
                    hr_speed_ratio = data.loc[valid_mask, 'speed'] / data.loc[valid_mask, 'heart_rate']
                    efficiency_metrics['心率效率'] = {
                        'mean': hr_speed_ratio.mean(),
                        'std': hr_speed_ratio.std(),
                        'efficiency_score': self._calculate_efficiency_score(hr_speed_ratio)
                    }
            
            # 轨迹效率
            if 'x_position' in data.columns and 'y_position' in data.columns:
                trajectory_efficiency = self._analyze_trajectory_efficiency(data)
                if trajectory_efficiency:
                    efficiency_metrics['轨迹效率'] = trajectory_efficiency
            
            # 综合效率评分
            overall_efficiency = self._calculate_overall_efficiency(efficiency_metrics)
            
            return {
                'efficiency_metrics': efficiency_metrics,
                'overall_efficiency': overall_efficiency,
                'recommendations': self._generate_efficiency_recommendations(efficiency_metrics)
            }, None
            
        except Exception as e:
            return None, f"运动效率分析失败: {str(e)}"
    
    def analyze_gait_pattern(self, data):
        """步态模式分析"""
        try:
            if 'speed' not in data.columns:
                return None, "数据不足或缺少速度数据"
            
            if len(data) < 50:
                return None, "数据量不足，至少需要50个数据点进行步态分析"
            
            # 过滤有效速度数据
            valid_speed_mask = data['speed'] > 0
            if valid_speed_mask.sum() < 20:
                return None, "有效速度数据不足，无法进行步态分析"
            
            # 步态周期检测
            speed_signal = data.loc[valid_speed_mask, 'speed'].values
            
            # 使用信号处理检测步态周期
            # 设置更合理的峰值检测参数
            mean_speed = np.mean(speed_signal)
            std_speed = np.std(speed_signal)
            height_threshold = max(mean_speed - 0.5 * std_speed, mean_speed * 0.8)
            
            peaks, _ = signal.find_peaks(speed_signal, 
                                       height=height_threshold,
                                       distance=max(5, len(speed_signal) // 20))  # 最小间距
            
            if len(peaks) < 3:
                return None, f"无法检测到足够的步态周期（仅检测到{len(peaks)}个峰值）"
            
            # 计算步态参数
            gait_cycles = np.diff(peaks)
            
            gait_analysis = {
                'cycle_count': len(gait_cycles),
                'avg_cycle_length': np.mean(gait_cycles),
                'cycle_variability': np.std(gait_cycles),
                'rhythm_consistency': 1 / (1 + np.std(gait_cycles)),  # 节律一致性
                'speed_variability': np.std(speed_signal),
                'gait_symmetry': self._calculate_gait_symmetry(speed_signal, peaks)
            }
            
            # 步态质量评估
            gait_quality = self._assess_gait_quality(gait_analysis)
            
            return {
                'gait_analysis': gait_analysis,
                'gait_quality': gait_quality,
                'recommendations': self._generate_gait_recommendations(gait_analysis)
            }, None
            
        except Exception as e:
            return None, f"步态分析失败: {str(e)}"
    
    def analyze_power_distribution(self, data):
        """功率分布分析"""
        try:
            if 'power' not in data.columns or len(data) < 20:
                return None, "数据不足或缺少功率数据"
            
            power_data = data['power'].dropna()
            
            # 功率区间分析
            power_zones = {
                '恢复区 (<150W)': len(power_data[power_data < 150]),
                '有氧区 (150-200W)': len(power_data[(power_data >= 150) & (power_data < 200)]),
                '阈值区 (200-250W)': len(power_data[(power_data >= 200) & (power_data < 250)]),
                '无氧区 (250-300W)': len(power_data[(power_data >= 250) & (power_data < 300)]),
                '神经肌肉区 (>300W)': len(power_data[power_data >= 300])
            }
            
            # 计算百分比
            total_points = len(power_data)
            power_zone_percentages = {
                zone: (count / total_points * 100) for zone, count in power_zones.items()
            }
            
            # 功率稳定性分析
            power_stability = {
                'coefficient_of_variation': (power_data.std() / power_data.mean()) * 100,
                'power_smoothness': self._calculate_power_smoothness(power_data),
                'peak_power': power_data.max(),
                'average_power': power_data.mean(),
                'normalized_power': self._calculate_normalized_power(power_data)
            }
            
            return {
                'power_zones': power_zones,
                'power_zone_percentages': power_zone_percentages,
                'power_stability': power_stability,
                'training_recommendations': self._generate_power_recommendations(power_zone_percentages)
            }, None
            
        except Exception as e:
            return None, f"功率分析失败: {str(e)}"
    
    def analyze_metabolic_cost(self, data):
        """代谢成本分析"""
        try:
            required_cols = ['heart_rate', 'speed', 'power']
            missing_cols = [col for col in required_cols if col not in data.columns]
            
            if missing_cols:
                return None, f"缺少必要的列: {missing_cols}"
            
            if len(data) < 10:
                return None, "数据不足"
            
            # 计算代谢指标
            metabolic_metrics = {}
            
            # 心率储备利用率
            max_hr_estimated = 220 - 30  # 假设30岁
            resting_hr = 60
            hr_reserve = max_hr_estimated - resting_hr
            hr_reserve_utilization = ((data['heart_rate'] - resting_hr) / hr_reserve * 100).mean()
            
            metabolic_metrics['心率储备利用率'] = hr_reserve_utilization
            
            # 运动经济性 (速度/心率)
            exercise_economy = (data['speed'] / data['heart_rate']).mean()
            metabolic_metrics['运动经济性'] = exercise_economy
            
            # 功率效率
            power_efficiency = (data['speed'] / data['power']).mean()
            metabolic_metrics['功率效率'] = power_efficiency
            
            # 代谢压力指数
            metabolic_stress = self._calculate_metabolic_stress(data)
            metabolic_metrics['代谢压力指数'] = metabolic_stress
            
            # 能量系统贡献
            energy_systems = self._analyze_energy_systems(data)
            
            return {
                'metabolic_metrics': metabolic_metrics,
                'energy_systems': energy_systems,
                'metabolic_efficiency_score': self._calculate_metabolic_efficiency(metabolic_metrics),
                'recommendations': self._generate_metabolic_recommendations(metabolic_metrics)
            }, None
            
        except Exception as e:
            return None, f"代谢分析失败: {str(e)}"
    
    def predict_injury_risk(self, data, athlete_profile=None):
        """损伤风险预测"""
        try:
            risk_factors = {}
            
            # 训练负荷风险
            if 'heart_rate' in data.columns:
                high_intensity_ratio = len(data[data['heart_rate'] > 180]) / len(data) * 100
                risk_factors['高强度训练比例'] = high_intensity_ratio
            
            # 运动模式不对称性
            if 'x_position' in data.columns and 'y_position' in data.columns:
                asymmetry_score = self._calculate_movement_asymmetry(data)
                risk_factors['运动不对称性'] = asymmetry_score
            
            # 疲劳累积
            if 'speed' in data.columns and len(data) > 20:
                fatigue_trend = self._calculate_fatigue_trend(data)
                risk_factors['疲劳累积'] = fatigue_trend
            
            # 功率输出变异性
            if 'power' in data.columns:
                power_variability = (data['power'].std() / data['power'].mean()) * 100
                risk_factors['功率变异性'] = power_variability
            
            # 综合风险评估
            overall_risk = self._calculate_overall_injury_risk(risk_factors)
            
            # 风险等级
            if overall_risk < 30:
                risk_level = "低风险"
                risk_color = "green"
            elif overall_risk < 60:
                risk_level = "中等风险"
                risk_color = "yellow"
            else:
                risk_level = "高风险"
                risk_color = "red"
            
            return {
                'risk_factors': risk_factors,
                'overall_risk_score': overall_risk,
                'risk_level': risk_level,
                'risk_color': risk_color,
                'prevention_strategies': self._generate_injury_prevention_strategies(risk_factors),
                'monitoring_recommendations': self._generate_monitoring_recommendations(risk_factors)
            }, None
            
        except Exception as e:
            return None, f"损伤风险预测失败: {str(e)}"
    
    def _calculate_efficiency_score(self, ratio_series):
        """计算效率分数"""
        if len(ratio_series) == 0 or ratio_series.isna().all():
            return 0
        
        # 过滤无效值
        valid_data = ratio_series.dropna()
        if len(valid_data) == 0:
            return 0
        
        # 标准化并转换为0-100分数
        data_range = valid_data.max() - valid_data.min()
        if data_range == 0:
            return 50  # 如果所有值相同，返回中等分数
        
        normalized = (valid_data - valid_data.min()) / data_range
        return normalized.mean() * 100
    
    def _analyze_trajectory_efficiency(self, data):
        """分析轨迹效率"""
        try:
            x_coords = data['x_position'].values
            y_coords = data['y_position'].values
            
            if len(x_coords) < 2 or len(y_coords) < 2:
                return None
            
            # 过滤无效坐标
            valid_mask = ~(np.isnan(x_coords) | np.isnan(y_coords))
            if valid_mask.sum() < 2:
                return None
            
            x_coords = x_coords[valid_mask]
            y_coords = y_coords[valid_mask]
            
            # 计算总距离
            distances = np.sqrt(np.diff(x_coords)**2 + np.diff(y_coords)**2)
            total_distance = np.sum(distances)
            
            if total_distance == 0:
                return None
            
            # 计算直线距离
            straight_distance = np.sqrt((x_coords[-1] - x_coords[0])**2 + (y_coords[-1] - y_coords[0])**2)
            
            # 轨迹效率 = 直线距离 / 实际距离
            trajectory_efficiency = straight_distance / total_distance
            
            return {
                'efficiency_ratio': trajectory_efficiency,
                'total_distance': total_distance,
                'straight_distance': straight_distance,
                'path_deviation': total_distance - straight_distance
            }
        except Exception:
            return None
    
    def _calculate_overall_efficiency(self, efficiency_metrics):
        """计算综合效率"""
        scores = []
        
        for metric_name, metric_data in efficiency_metrics.items():
            if isinstance(metric_data, dict) and 'efficiency_score' in metric_data:
                scores.append(metric_data['efficiency_score'])
            elif isinstance(metric_data, dict) and 'efficiency_ratio' in metric_data:
                scores.append(metric_data['efficiency_ratio'] * 100)
        
        return np.mean(scores) if scores else 0
    
    def _generate_efficiency_recommendations(self, efficiency_metrics):
        """生成效率改善建议"""
        recommendations = []
        
        for metric_name, metric_data in efficiency_metrics.items():
            if isinstance(metric_data, dict):
                if 'efficiency_score' in metric_data and metric_data['efficiency_score'] < 60:
                    if '速度功率比' in metric_name:
                        recommendations.append("建议进行功率训练以提高速度-功率效率")
                    elif '心率效率' in metric_name:
                        recommendations.append("建议进行有氧训练以提高心率效率")
                elif 'efficiency_ratio' in metric_data and metric_data['efficiency_ratio'] < 0.8:
                    recommendations.append("建议改善运动轨迹，减少不必要的路径偏移")
        
        if not recommendations:
            recommendations.append("当前运动效率良好，继续保持")
        
        return recommendations
    
    def _calculate_gait_symmetry(self, speed_signal, peaks):
        """计算步态对称性"""
        if len(peaks) < 4:
            return 0.5
        
        # 计算左右步的差异（简化版）
        left_steps = peaks[::2]  # 奇数步
        right_steps = peaks[1::2]  # 偶数步
        
        if len(left_steps) == 0 or len(right_steps) == 0:
            return 0.5
        
        left_intervals = np.diff(left_steps) if len(left_steps) > 1 else [0]
        right_intervals = np.diff(right_steps) if len(right_steps) > 1 else [0]
        
        # 对称性 = 1 - |左右差异|/平均值
        if len(left_intervals) > 0 and len(right_intervals) > 0:
            left_avg = np.mean(left_intervals)
            right_avg = np.mean(right_intervals)
            symmetry = 1 - abs(left_avg - right_avg) / ((left_avg + right_avg) / 2 + 1e-8)
            return max(0, min(1, symmetry))
        
        return 0.5
    
    def _assess_gait_quality(self, gait_analysis):
        """评估步态质量"""
        quality_score = 0
        
        # 节律一致性权重40%
        quality_score += gait_analysis['rhythm_consistency'] * 40
        
        # 步态对称性权重30%
        quality_score += gait_analysis['gait_symmetry'] * 30
        
        # 速度稳定性权重30%
        speed_stability = 1 / (1 + gait_analysis['speed_variability'] / 10)
        quality_score += speed_stability * 30
        
        if quality_score >= 80:
            return {"score": quality_score, "level": "优秀", "color": "green"}
        elif quality_score >= 60:
            return {"score": quality_score, "level": "良好", "color": "blue"}
        elif quality_score >= 40:
            return {"score": quality_score, "level": "一般", "color": "yellow"}
        else:
            return {"score": quality_score, "level": "需改善", "color": "red"}
    
    def _generate_gait_recommendations(self, gait_analysis):
        """生成步态改善建议"""
        recommendations = []
        
        if gait_analysis['rhythm_consistency'] < 0.7:
            recommendations.append("建议进行节拍器训练以提高步态节律一致性")
        
        if gait_analysis['gait_symmetry'] < 0.8:
            recommendations.append("建议进行单腿训练以改善步态对称性")
        
        if gait_analysis['speed_variability'] > 5:
            recommendations.append("建议进行匀速训练以提高速度稳定性")
        
        if gait_analysis['cycle_variability'] > 10:
            recommendations.append("建议进行步频训练以提高步态周期稳定性")
        
        if not recommendations:
            recommendations.append("步态模式良好，继续保持当前训练")
        
        return recommendations
    
    def _calculate_power_smoothness(self, power_data):
        """计算功率平滑度"""
        if len(power_data) < 3:
            return 0
        
        # 计算功率变化的平滑度
        power_diff = np.diff(power_data)
        smoothness = 1 / (1 + np.std(power_diff))
        return smoothness
    
    def _calculate_normalized_power(self, power_data):
        """计算标准化功率"""
        # 简化的标准化功率计算
        if len(power_data) < 30:
            return power_data.mean()
        
        # 30秒滚动平均的四次方的平均值的四次方根
        rolling_avg = pd.Series(power_data).rolling(window=30, min_periods=1).mean()
        fourth_power_avg = np.mean(rolling_avg ** 4)
        normalized_power = fourth_power_avg ** 0.25
        
        return normalized_power
    
    def _generate_power_recommendations(self, power_zone_percentages):
        """生成功率训练建议"""
        recommendations = []
        
        recovery_pct = power_zone_percentages.get('恢复区 (<150W)', 0)
        aerobic_pct = power_zone_percentages.get('有氧区 (150-200W)', 0)
        threshold_pct = power_zone_percentages.get('阈值区 (200-250W)', 0)
        anaerobic_pct = power_zone_percentages.get('无氧区 (250-300W)', 0)
        neuromuscular_pct = power_zone_percentages.get('神经肌肉区 (>300W)', 0)
        
        if recovery_pct > 60:
            recommendations.append("训练强度偏低，建议增加中高强度训练")
        
        if aerobic_pct < 30:
            recommendations.append("有氧基础不足，建议增加有氧耐力训练")
        
        if threshold_pct < 10:
            recommendations.append("阈值功率训练不足，建议增加阈值区间训练")
        
        if anaerobic_pct > 20:
            recommendations.append("无氧训练比例过高，注意恢复和有氧基础")
        
        if neuromuscular_pct > 10:
            recommendations.append("高强度训练比例过高，需要充分恢复")
        
        if not recommendations:
            recommendations.append("功率分布合理，继续保持当前训练结构")
        
        return recommendations
    
    def _calculate_metabolic_stress(self, data):
        """计算代谢压力指数"""
        # 基于心率和功率的综合代谢压力
        hr_stress = (data['heart_rate'] - 60) / 160  # 标准化心率压力
        power_stress = data['power'] / 300  # 标准化功率压力
        
        # 综合代谢压力
        metabolic_stress = (hr_stress + power_stress).mean() * 100
        return min(100, max(0, metabolic_stress))
    
    def _analyze_energy_systems(self, data):
        """分析能量系统贡献"""
        # 基于心率区间估算能量系统贡献
        hr_data = data['heart_rate']
        
        # 有氧系统 (心率 < 150)
        aerobic_contribution = len(hr_data[hr_data < 150]) / len(hr_data) * 100
        
        # 有氧-无氧混合 (心率 150-180)
        mixed_contribution = len(hr_data[(hr_data >= 150) & (hr_data < 180)]) / len(hr_data) * 100
        
        # 无氧系统 (心率 >= 180)
        anaerobic_contribution = len(hr_data[hr_data >= 180]) / len(hr_data) * 100
        
        return {
            '有氧系统': aerobic_contribution,
            '混合系统': mixed_contribution,
            '无氧系统': anaerobic_contribution
        }
    
    def _calculate_metabolic_efficiency(self, metabolic_metrics):
        """计算代谢效率分数"""
        # 综合多个代谢指标计算效率分数
        efficiency_score = 0
        
        # 运动经济性贡献 (40%)
        if '运动经济性' in metabolic_metrics:
            economy_score = min(100, metabolic_metrics['运动经济性'] * 1000)  # 标准化
            efficiency_score += economy_score * 0.4
        
        # 功率效率贡献 (30%)
        if '功率效率' in metabolic_metrics:
            power_eff_score = min(100, metabolic_metrics['功率效率'] * 500)  # 标准化
            efficiency_score += power_eff_score * 0.3
        
        # 心率储备利用率贡献 (30%) - 适中最好
        if '心率储备利用率' in metabolic_metrics:
            hr_util = metabolic_metrics['心率储备利用率']
            hr_score = 100 - abs(hr_util - 70)  # 70%为最佳利用率
            efficiency_score += max(0, hr_score) * 0.3
        
        return min(100, max(0, efficiency_score))
    
    def _generate_metabolic_recommendations(self, metabolic_metrics):
        """生成代谢训练建议"""
        recommendations = []
        
        if '心率储备利用率' in metabolic_metrics:
            hr_util = metabolic_metrics['心率储备利用率']
            if hr_util < 50:
                recommendations.append("心率储备利用率偏低，建议增加训练强度")
            elif hr_util > 85:
                recommendations.append("心率储备利用率过高，注意训练恢复")
        
        if '运动经济性' in metabolic_metrics:
            if metabolic_metrics['运动经济性'] < 0.1:
                recommendations.append("运动经济性有待提高，建议进行技术训练")
        
        if '功率效率' in metabolic_metrics:
            if metabolic_metrics['功率效率'] < 0.05:
                recommendations.append("功率效率偏低，建议进行力量训练")
        
        if '代谢压力指数' in metabolic_metrics:
            if metabolic_metrics['代谢压力指数'] > 80:
                recommendations.append("代谢压力过高，需要增加恢复时间")
        
        if not recommendations:
            recommendations.append("代谢指标良好，继续保持当前训练")
        
        return recommendations
    
    def _calculate_movement_asymmetry(self, data):
        """计算运动不对称性"""
        x_coords = data['x_position'].values
        y_coords = data['y_position'].values
        
        # 计算左右偏移
        x_center = np.mean(x_coords)
        left_deviation = np.mean(np.abs(x_coords[x_coords < x_center] - x_center))
        right_deviation = np.mean(np.abs(x_coords[x_coords >= x_center] - x_center))
        
        # 不对称性分数
        if left_deviation + right_deviation == 0:
            return 0
        
        asymmetry = abs(left_deviation - right_deviation) / (left_deviation + right_deviation) * 100
        return asymmetry
    
    def _calculate_fatigue_trend(self, data):
        """计算疲劳趋势"""
        speed_data = data['speed'].values
        
        # 使用线性回归计算速度下降趋势
        x = np.arange(len(speed_data))
        trend = np.polyfit(x, speed_data, 1)[0]
        
        # 转换为疲劳分数 (负趋势表示疲劳)
        fatigue_score = max(0, -trend * 10)  # 标准化
        return min(100, fatigue_score)
    
    def _calculate_overall_injury_risk(self, risk_factors):
        """计算综合损伤风险"""
        risk_score = 0
        factor_count = 0
        
        for factor_name, factor_value in risk_factors.items():
            if '高强度训练比例' in factor_name:
                # 高强度训练比例过高增加风险
                if factor_value > 30:
                    risk_score += (factor_value - 30) * 2
            elif '运动不对称性' in factor_name:
                # 不对称性增加风险
                risk_score += factor_value
            elif '疲劳累积' in factor_name:
                # 疲劳累积增加风险
                risk_score += factor_value
            elif '功率变异性' in factor_name:
                # 功率变异性过高增加风险
                if factor_value > 20:
                    risk_score += (factor_value - 20)
            
            factor_count += 1
        
        # 平均风险分数
        if factor_count > 0:
            risk_score = risk_score / factor_count
        
        return min(100, max(0, risk_score))
    
    def _generate_injury_prevention_strategies(self, risk_factors):
        """生成损伤预防策略"""
        strategies = []
        
        for factor_name, factor_value in risk_factors.items():
            if '高强度训练比例' in factor_name and factor_value > 30:
                strategies.append("减少高强度训练比例，增加恢复时间")
            
            if '运动不对称性' in factor_name and factor_value > 15:
                strategies.append("进行单侧训练和平衡性训练")
            
            if '疲劳累积' in factor_name and factor_value > 60:
                strategies.append("增加休息日，进行积极恢复")
            
            if '功率变异性' in factor_name and factor_value > 25:
                strategies.append("进行技术训练，提高动作一致性")
        
        # 通用预防策略
        strategies.extend([
            "定期进行柔韧性训练",
            "保持充足的睡眠和营养",
            "定期进行身体评估"
        ])
        
        return strategies
    
    def _generate_monitoring_recommendations(self, risk_factors):
        """生成监控建议"""
        recommendations = []
        
        high_risk_factors = [name for name, value in risk_factors.items() if value > 60]
        
        if high_risk_factors:
            recommendations.append("建议每日监控训练负荷和恢复状态")
            recommendations.append("定期进行功能性动作筛查")
        
        recommendations.extend([
            "监控主观疲劳感受",
            "记录睡眠质量和心率变异性",
            "定期评估运动技术"
        ])
        
        return recommendations