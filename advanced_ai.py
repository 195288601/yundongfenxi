"""
AI驱动的高级运动分析模块
包含运动表现预测、个性化训练建议、智能异常检测等功能
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score
import warnings
warnings.filterwarnings('ignore')

class AdvancedAIAnalyzer:
    def __init__(self):
        self.performance_model = None
        self.anomaly_detector = None
        self.scaler = StandardScaler()
        
    def train_performance_prediction_model(self, data):
        """训练运动表现预测模型"""
        try:
            # 准备特征和目标变量 - 使用实际的列名
            features = ['heart_rate', 'x_position', 'y_position', 'power']
            target = 'speed'
            
            # 检查必要的列是否存在
            missing_cols = [col for col in features + [target] if col not in data.columns]
            if missing_cols:
                return None, f"缺少必要的列: {missing_cols}"
            
            # 数据预处理
            X = data[features].dropna()
            y = data[target].loc[X.index]
            
            if len(X) < 10:
                return None, "数据量不足，无法训练模型"
            
            # 分割训练和测试数据
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            
            # 标准化特征
            X_train_scaled = self.scaler.fit_transform(X_train)
            X_test_scaled = self.scaler.transform(X_test)
            
            # 训练随机森林模型
            self.performance_model = RandomForestRegressor(
                n_estimators=100, random_state=42, max_depth=10
            )
            self.performance_model.fit(X_train_scaled, y_train)
            
            # 评估模型
            y_pred = self.performance_model.predict(X_test_scaled)
            mse = mean_squared_error(y_test, y_pred)
            r2 = r2_score(y_test, y_pred)
            
            return {
                'model_trained': True,
                'mse': mse,
                'r2_score': r2,
                'feature_importance': dict(zip(features, self.performance_model.feature_importances_))
            }, None
            
        except Exception as e:
            return None, f"模型训练失败: {str(e)}"
    
    def predict_performance(self, heart_rate, x_coord, y_coord, power):
        """预测运动表现"""
        if self.performance_model is None:
            return None, "模型未训练"
        
        try:
            # 准备输入数据
            input_data = np.array([[heart_rate, x_coord, y_coord, power]])
            input_scaled = self.scaler.transform(input_data)
            
            # 预测
            prediction = self.performance_model.predict(input_scaled)[0]
            
            # 计算置信区间（简化版）
            confidence = min(0.95, max(0.6, self.performance_model.score(input_scaled, [prediction])))
            
            return {
                'predicted_speed': prediction,
                'confidence': confidence,
                'recommendation': self._generate_performance_recommendation(prediction, heart_rate, power)
            }, None
            
        except Exception as e:
            return None, f"预测失败: {str(e)}"
    
    def detect_anomalies(self, data):
        """智能异常检测"""
        try:
            features = ['heart_rate', 'speed', 'x_position', 'y_position', 'power']
            
            # 检查必要的列
            available_features = [col for col in features if col in data.columns]
            if len(available_features) < 3:
                return None, "可用特征不足，无法进行异常检测"
            
            # 准备数据
            X = data[available_features].dropna()
            if len(X) < 10:
                return None, "数据量不足，无法进行异常检测"
            
            # 训练异常检测模型
            self.anomaly_detector = IsolationForest(
                contamination=0.1, random_state=42
            )
            anomaly_labels = self.anomaly_detector.fit_predict(X)
            
            # 计算异常分数
            anomaly_scores = self.anomaly_detector.decision_function(X)
            
            # 创建结果DataFrame
            results = data.loc[X.index].copy()
            results['异常标签'] = anomaly_labels
            results['异常分数'] = anomaly_scores
            results['是否异常'] = anomaly_labels == -1
            
            # 统计信息
            anomaly_count = sum(anomaly_labels == -1)
            anomaly_rate = anomaly_count / len(anomaly_labels) * 100
            
            return {
                'anomaly_data': results,
                'anomaly_count': anomaly_count,
                'anomaly_rate': anomaly_rate,
                'total_samples': len(anomaly_labels),
                'anomaly_analysis': self._analyze_anomalies(results[results['是否异常']])
            }, None
            
        except Exception as e:
            return None, f"异常检测失败: {str(e)}"
    
    def generate_personalized_training_plan(self, athlete_data, target_performance):
        """生成个性化训练建议"""
        try:
            # 分析运动员当前表现
            current_stats = {
                '平均心率': athlete_data['heart_rate'].mean(),
                '最大心率': athlete_data['heart_rate'].max(),
                '平均速度': athlete_data['speed'].mean(),
                '最大速度': athlete_data['speed'].max(),
                '平均功率': athlete_data['power'].mean() if 'power' in athlete_data.columns else 0
            }
            
            # 计算表现差距
            speed_gap = target_performance - current_stats['平均速度']
            
            # 生成训练建议
            recommendations = []
            
            if speed_gap > 0:
                if current_stats['平均心率'] < 150:
                    recommendations.append({
                        'type': '有氧训练',
                        'description': '增加有氧耐力训练，目标心率区间: 140-160 bpm',
                        'duration': '30-45分钟',
                        'frequency': '每周3-4次'
                    })
                
                if current_stats['平均功率'] < 200:
                    recommendations.append({
                        'type': '力量训练',
                        'description': '增加爆发力训练，提高功率输出',
                        'duration': '45-60分钟',
                        'frequency': '每周2-3次'
                    })
                
                recommendations.append({
                    'type': '间歇训练',
                    'description': f'高强度间歇训练，目标速度: {target_performance:.1f} km/h',
                    'duration': '20-30分钟',
                    'frequency': '每周2次'
                })
            
            # 恢复建议
            if current_stats['最大心率'] > 180:
                recommendations.append({
                    'type': '恢复训练',
                    'description': '低强度恢复训练，心率控制在120-140 bpm',
                    'duration': '20-30分钟',
                    'frequency': '每周2-3次'
                })
            
            # 营养建议
            nutrition_advice = self._generate_nutrition_advice(current_stats, speed_gap)
            
            return {
                'current_performance': current_stats,
                'performance_gap': speed_gap,
                'training_recommendations': recommendations,
                'nutrition_advice': nutrition_advice,
                'estimated_improvement_time': self._estimate_improvement_time(speed_gap)
            }, None
            
        except Exception as e:
            return None, f"训练计划生成失败: {str(e)}"
    
    def _generate_performance_recommendation(self, predicted_speed, heart_rate, power):
        """生成表现建议"""
        recommendations = []
        
        if predicted_speed < 15:
            recommendations.append("建议增加训练强度")
        elif predicted_speed > 25:
            recommendations.append("表现优秀，保持当前训练节奏")
        
        if heart_rate > 180:
            recommendations.append("心率过高，注意休息和恢复")
        elif heart_rate < 120:
            recommendations.append("可以适当增加训练强度")
        
        if power < 150:
            recommendations.append("建议增加力量训练")
        
        return "; ".join(recommendations) if recommendations else "继续保持良好状态"
    
    def _analyze_anomalies(self, anomaly_data):
        """分析异常数据"""
        if len(anomaly_data) == 0:
            return "未发现显著异常"
        
        analysis = []
        
        # 心率异常
        if 'heart_rate' in anomaly_data.columns:
            high_hr = anomaly_data[anomaly_data['heart_rate'] > 190]
            if len(high_hr) > 0:
                analysis.append(f"发现{len(high_hr)}个心率过高的异常点")
        
        # 速度异常
        if 'speed' in anomaly_data.columns:
            speed_std = anomaly_data['speed'].std()
            if speed_std > 5:
                analysis.append("速度变化异常，可能存在设备故障或运动员状态问题")
        
        return "; ".join(analysis) if analysis else "异常数据需要进一步分析"
    
    def _generate_nutrition_advice(self, current_stats, performance_gap):
        """生成营养建议"""
        advice = []
        
        if performance_gap > 3:
            advice.append("增加碳水化合物摄入，提供更多能量")
            advice.append("补充优质蛋白质，促进肌肉恢复")
        
        if current_stats['最大心率'] > 180:
            advice.append("注意电解质平衡，及时补充水分")
        
        advice.append("训练前2小时避免大量进食")
        advice.append("训练后30分钟内补充蛋白质和碳水化合物")
        
        return advice
    
    def _estimate_improvement_time(self, performance_gap):
        """估算改善时间"""
        if performance_gap <= 1:
            return "2-4周"
        elif performance_gap <= 3:
            return "1-2个月"
        elif performance_gap <= 5:
            return "2-3个月"
        else:
            return "3-6个月"
    
    def fatigue_assessment(self, data, athlete_id=None):
        """疲劳度评估"""
        try:
            # 如果指定了运动员ID，筛选数据
            if athlete_id:
                data = data[data['运动员ID'] == athlete_id]
            
            if len(data) < 5:
                return None, "数据不足，无法评估疲劳度"
            
            # 计算疲劳指标
            recent_data = data.tail(10)  # 最近10条记录
            
            # 心率变异性（简化版）
            hr_variability = recent_data['heart_rate'].std()
            
            # 速度下降趋势
            speed_trend = np.polyfit(range(len(recent_data)), recent_data['speed'], 1)[0]
            
            # 功率下降
            if 'power' in recent_data.columns:
                power_trend = np.polyfit(range(len(recent_data)), recent_data['power'], 1)[0]
            else:
                power_trend = 0
            
            # 计算疲劳分数 (0-100)
            fatigue_score = 0
            
            # 心率变异性影响
            if hr_variability > 15:
                fatigue_score += 30
            elif hr_variability > 10:
                fatigue_score += 15
            
            # 速度下降影响
            if speed_trend < -0.5:
                fatigue_score += 40
            elif speed_trend < -0.2:
                fatigue_score += 20
            
            # 功率下降影响
            if power_trend < -5:
                fatigue_score += 30
            elif power_trend < -2:
                fatigue_score += 15
            
            # 确保分数在0-100范围内
            fatigue_score = min(100, max(0, fatigue_score))
            
            # 疲劳等级
            if fatigue_score < 30:
                fatigue_level = "轻度疲劳"
                recommendation = "可以继续正常训练"
            elif fatigue_score < 60:
                fatigue_level = "中度疲劳"
                recommendation = "建议降低训练强度，增加休息时间"
            else:
                fatigue_level = "重度疲劳"
                recommendation = "建议暂停高强度训练，专注恢复"
            
            return {
                'fatigue_score': fatigue_score,
                'fatigue_level': fatigue_level,
                'hr_variability': hr_variability,
                'speed_trend': speed_trend,
                'power_trend': power_trend,
                'recommendation': recommendation,
                'recovery_time': self._estimate_recovery_time(fatigue_score)
            }, None
            
        except Exception as e:
            return None, f"疲劳度评估失败: {str(e)}"
    
    def _estimate_recovery_time(self, fatigue_score):
        """估算恢复时间"""
        if fatigue_score < 30:
            return "6-12小时"
        elif fatigue_score < 60:
            return "1-2天"
        else:
            return "2-5天"