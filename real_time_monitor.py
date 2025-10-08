"""
实时数据监控模块
支持实时数据流处理、警报系统和实时图表更新
"""

import pandas as pd
import numpy as np
import time
from datetime import datetime, timedelta
import json
import threading
from queue import Queue
import streamlit as st

class RealTimeMonitor:
    def __init__(self):
        self.data_queue = Queue()
        self.alert_queue = Queue()
        self.monitoring = False
        self.alert_rules = {}
        self.current_data = pd.DataFrame()
        
    def add_alert_rule(self, rule_name, condition_func, message, severity='warning'):
        """添加警报规则"""
        self.alert_rules[rule_name] = {
            'condition': condition_func,
            'message': message,
            'severity': severity,
            'last_triggered': None
        }
    
    def setup_default_alert_rules(self):
        """设置默认警报规则"""
        # 心率过高警报
        self.add_alert_rule(
            'high_heart_rate',
            lambda data: data['心率'].iloc[-1] > 190 if len(data) > 0 and '心率' in data.columns else False,
            '心率过高警报：当前心率超过190 bpm',
            'critical'
        )
        
        # 心率过低警报
        self.add_alert_rule(
            'low_heart_rate',
            lambda data: data['心率'].iloc[-1] < 60 if len(data) > 0 and '心率' in data.columns else False,
            '心率过低警报：当前心率低于60 bpm',
            'warning'
        )
        
        # 速度异常警报
        self.add_alert_rule(
            'speed_anomaly',
            lambda data: self._check_speed_anomaly(data),
            '速度异常警报：检测到异常的速度变化',
            'warning'
        )
        
        # 功率下降警报
        self.add_alert_rule(
            'power_drop',
            lambda data: self._check_power_drop(data),
            '功率下降警报：功率输出显著下降',
            'info'
        )
        
        # 疲劳警报
        self.add_alert_rule(
            'fatigue_alert',
            lambda data: self._check_fatigue_indicators(data),
            '疲劳警报：检测到疲劳指标',
            'warning'
        )
    
    def _check_speed_anomaly(self, data):
        """检查速度异常"""
        if len(data) < 5:
            return False
        
        # 兼容中英文列名
        speed_col = 'speed' if 'speed' in data.columns else '速度'
        if speed_col not in data.columns:
            return False
        
        recent_speeds = data[speed_col].tail(5)
        speed_std = recent_speeds.std()
        speed_mean = recent_speeds.mean()
        
        # 如果最新速度偏离平均值超过2个标准差
        latest_speed = recent_speeds.iloc[-1]
        return abs(latest_speed - speed_mean) > 2 * speed_std and speed_std > 3
    
    def _check_power_drop(self, data):
        """检查功率下降"""
        if len(data) < 10 or '功率' not in data.columns:
            return False
        
        recent_power = data['功率'].tail(10)
        if len(recent_power) < 10:
            return False
        
        # 计算功率趋势
        trend = np.polyfit(range(len(recent_power)), recent_power, 1)[0]
        return trend < -10  # 功率下降超过10W/分钟
    
    def _check_fatigue_indicators(self, data):
        """检查疲劳指标"""
        if len(data) < 15:
            return False
        
        recent_data = data.tail(15)
        
        # 心率变异性增加
        hr_col = 'heart_rate' if 'heart_rate' in recent_data.columns else '心率'
        hr_variability = recent_data[hr_col].std() if hr_col in recent_data.columns else 0
        
        # 速度下降
        speed_trend = 0
        speed_col = 'speed' if 'speed' in recent_data.columns else '速度'
        if speed_col in recent_data.columns:
            speed_trend = np.polyfit(range(len(recent_data)), recent_data[speed_col], 1)[0]
        
        # 疲劳指标：心率变异性高且速度下降
        return hr_variability > 20 and speed_trend < -0.3
    
    def process_new_data(self, new_data_point):
        """处理新的数据点"""
        try:
            # 添加时间戳
            if 'timestamp' not in new_data_point:
                new_data_point['timestamp'] = datetime.now()
            
            # 将新数据添加到队列
            self.data_queue.put(new_data_point)
            
            # 更新当前数据
            new_row = pd.DataFrame([new_data_point])
            self.current_data = pd.concat([self.current_data, new_row], ignore_index=True)
            
            # 保持数据窗口大小（最近1000个数据点）
            if len(self.current_data) > 1000:
                self.current_data = self.current_data.tail(1000).reset_index(drop=True)
            
            # 检查警报规则
            self._check_alerts()
            
            return True
            
        except Exception as e:
            print(f"处理数据失败: {str(e)}")
            return False
    
    def _check_alerts(self):
        """检查所有警报规则"""
        current_time = datetime.now()
        
        for rule_name, rule in self.alert_rules.items():
            try:
                # 检查条件
                if rule['condition'](self.current_data):
                    # 避免重复警报（5分钟内不重复）
                    if (rule['last_triggered'] is None or 
                        current_time - rule['last_triggered'] > timedelta(minutes=5)):
                        
                        alert = {
                            'rule_name': rule_name,
                            'message': rule['message'],
                            'severity': rule['severity'],
                            'timestamp': current_time,
                            'data_snapshot': self.current_data.tail(1).to_dict('records')[0] if len(self.current_data) > 0 else {}
                        }
                        
                        self.alert_queue.put(alert)
                        rule['last_triggered'] = current_time
                        
            except Exception as e:
                print(f"警报规则 {rule_name} 检查失败: {str(e)}")
    
    def get_alerts(self, max_alerts=10):
        """获取最新的警报"""
        alerts = []
        count = 0
        
        while not self.alert_queue.empty() and count < max_alerts:
            alerts.append(self.alert_queue.get())
            count += 1
        
        return alerts
    
    def get_real_time_stats(self):
        """获取实时统计信息"""
        if len(self.current_data) == 0:
            return {}
        
        recent_data = self.current_data.tail(10)
        
        stats = {
            'data_points': len(self.current_data),
            'last_update': datetime.now().strftime('%H:%M:%S'),
            'current_metrics': {}
        }
        
        # 计算当前指标
        for col in ['心率', '速度', '功率']:
            if col in recent_data.columns:
                stats['current_metrics'][col] = {
                    'current': recent_data[col].iloc[-1] if len(recent_data) > 0 else 0,
                    'avg_10': recent_data[col].mean(),
                    'trend': self._calculate_trend(recent_data[col])
                }
        
        return stats
    
    def _calculate_trend(self, series):
        """计算趋势"""
        if len(series) < 3:
            return 'stable'
        
        trend = np.polyfit(range(len(series)), series, 1)[0]
        
        if trend > 0.5:
            return 'increasing'
        elif trend < -0.5:
            return 'decreasing'
        else:
            return 'stable'
    
    def generate_real_time_data(self, athlete_id='A001', duration_minutes=60):
        """生成模拟实时数据（用于演示）"""
        base_time = datetime.now()
        
        # 基础参数
        base_hr = np.random.normal(150, 10)
        base_speed = np.random.normal(20, 3)
        base_power = np.random.normal(200, 30)
        
        data_points = []
        
        for i in range(duration_minutes * 6):  # 每10秒一个数据点
            timestamp = base_time + timedelta(seconds=i * 10)
            
            # 添加一些变化和噪声
            hr_noise = np.random.normal(0, 5)
            speed_noise = np.random.normal(0, 1)
            power_noise = np.random.normal(0, 15)
            
            # 模拟疲劳效应（随时间递减）
            fatigue_factor = 1 - (i / (duration_minutes * 6)) * 0.1
            
            data_point = {
                'timestamp': timestamp,
                '运动员ID': athlete_id,
                '心率': max(60, base_hr + hr_noise + np.sin(i/10) * 10),
                '速度': max(5, (base_speed + speed_noise) * fatigue_factor),
                'X坐标': np.random.uniform(-100, 100),
                'Y坐标': np.random.uniform(-100, 100),
                '功率': max(50, (base_power + power_noise) * fatigue_factor)
            }
            
            data_points.append(data_point)
        
        return data_points
    
    def start_monitoring(self):
        """开始监控"""
        self.monitoring = True
        self.setup_default_alert_rules()
    
    def stop_monitoring(self):
        """停止监控"""
        self.monitoring = False
    
    def export_monitoring_data(self):
        """导出监控数据"""
        if len(self.current_data) == 0:
            return None
        
        return {
            'data': self.current_data.to_dict('records'),
            'export_time': datetime.now().isoformat(),
            'total_records': len(self.current_data)
        }

class AlertManager:
    """警报管理器"""
    
    @staticmethod
    def format_alert_message(alert):
        """格式化警报消息"""
        severity_icons = {
            'critical': '🚨',
            'warning': '⚠️',
            'info': 'ℹ️'
        }
        
        icon = severity_icons.get(alert['severity'], '📢')
        timestamp = alert['timestamp'].strftime('%H:%M:%S')
        
        return f"{icon} [{timestamp}] {alert['message']}"
    
    @staticmethod
    def get_severity_color(severity):
        """获取严重程度对应的颜色"""
        colors = {
            'critical': '#ff4444',
            'warning': '#ffaa00',
            'info': '#4444ff'
        }
        return colors.get(severity, '#666666')
    
    @staticmethod
    def should_notify(alert, notification_settings):
        """判断是否应该发送通知"""
        # 根据通知设置判断
        if not notification_settings.get('enabled', True):
            return False
        
        severity_levels = ['info', 'warning', 'critical']
        min_severity = notification_settings.get('min_severity', 'warning')
        
        if min_severity not in severity_levels:
            return True
        
        min_level_index = severity_levels.index(min_severity)
        alert_level_index = severity_levels.index(alert['severity'])
        
        return alert_level_index >= min_level_index