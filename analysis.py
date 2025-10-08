import pandas as pd
import numpy as np
from scipy import stats
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
import warnings
warnings.filterwarnings('ignore')

try:
    from prophet import Prophet
    PROPHET_AVAILABLE = True
except ImportError:
    PROPHET_AVAILABLE = False

class SportsAnalyzer:
    """运动表现分析类"""
    
    def __init__(self):
        self.scaler = StandardScaler()
    
    def basic_statistics(self, df: pd.DataFrame) -> dict:
        """
        计算基础统计信息
        
        Args:
            df: 数据框
            
        Returns:
            dict: 统计信息字典
        """
        numeric_columns = ['speed', 'heart_rate', 'power', 'x_position', 'y_position']
        stats_dict = {}
        
        for col in numeric_columns:
            if col in df.columns:
                stats_dict[col] = {
                    'mean': df[col].mean(),
                    'median': df[col].median(),
                    'std': df[col].std(),
                    'min': df[col].min(),
                    'max': df[col].max(),
                    'q25': df[col].quantile(0.25),
                    'q75': df[col].quantile(0.75)
                }
        
        return stats_dict
    
    def athlete_comparison(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        运动员对比分析
        
        Args:
            df: 数据框
            
        Returns:
            pd.DataFrame: 运动员对比结果
        """
        if 'athlete_id' not in df.columns:
            return pd.DataFrame()
        
        numeric_columns = ['speed', 'heart_rate', 'power']
        available_columns = [col for col in numeric_columns if col in df.columns]
        
        comparison = df.groupby('athlete_id')[available_columns].agg([
            'mean', 'max', 'std', 'count'
        ]).round(2)
        
        # 计算排名
        for col in available_columns:
            comparison[(col, 'rank_mean')] = comparison[(col, 'mean')].rank(ascending=False)
            comparison[(col, 'rank_max')] = comparison[(col, 'max')].rank(ascending=False)
        
        return comparison
    
    def correlation_analysis(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        相关性分析
        
        Args:
            df: 数据框
            
        Returns:
            pd.DataFrame: 相关性矩阵
        """
        numeric_columns = ['speed', 'heart_rate', 'power', 'x_position', 'y_position']
        available_columns = [col for col in numeric_columns if col in df.columns]
        
        if len(available_columns) < 2:
            return pd.DataFrame()
        
        correlation_matrix = df[available_columns].corr()
        return correlation_matrix
    
    def time_series_analysis(self, df: pd.DataFrame, metric: str = 'speed') -> dict:
        """
        时间序列分析
        
        Args:
            df: 数据框
            metric: 分析的指标
            
        Returns:
            dict: 时间序列分析结果
        """
        if 'timestamp' not in df.columns or metric not in df.columns:
            return {}
        
        # 按时间排序
        df_sorted = df.sort_values('timestamp')
        
        # 重采样到小时级别
        df_hourly = df_sorted.set_index('timestamp').resample('H')[metric].mean()
        
        # 计算趋势
        x = np.arange(len(df_hourly))
        y = df_hourly.values
        
        # 去除NaN值
        mask = ~np.isnan(y)
        if mask.sum() < 2:
            return {}
        
        slope, intercept, r_value, p_value, std_err = stats.linregress(x[mask], y[mask])
        
        result = {
            'trend_slope': slope,
            'trend_r_squared': r_value**2,
            'trend_p_value': p_value,
            'hourly_data': df_hourly,
            'trend_direction': 'increasing' if slope > 0 else 'decreasing' if slope < 0 else 'stable'
        }
        
        return result
    
    def performance_clustering(self, df: pd.DataFrame, n_clusters: int = 3) -> dict:
        """
        运动表现聚类分析
        
        Args:
            df: 数据框
            n_clusters: 聚类数量
            
        Returns:
            dict: 聚类分析结果
        """
        feature_columns = ['speed', 'heart_rate', 'power']
        available_columns = [col for col in feature_columns if col in df.columns]
        
        if len(available_columns) < 2:
            return {}
        
        # 准备数据
        X = df[available_columns].dropna()
        if len(X) < n_clusters:
            return {}
        
        # 标准化
        X_scaled = self.scaler.fit_transform(X)
        
        # K-means聚类
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        clusters = kmeans.fit_predict(X_scaled)
        
        # 计算轮廓系数
        silhouette_avg = silhouette_score(X_scaled, clusters)
        
        # 聚类中心
        centers = self.scaler.inverse_transform(kmeans.cluster_centers_)
        centers_df = pd.DataFrame(centers, columns=available_columns)
        
        # 为每个聚类添加标签
        cluster_labels = []
        for i in range(n_clusters):
            center = centers_df.iloc[i]
            if 'speed' in available_columns and 'heart_rate' in available_columns:
                if center['speed'] > centers_df['speed'].mean():
                    if center['heart_rate'] > centers_df['heart_rate'].mean():
                        label = f"高强度组 {i+1}"
                    else:
                        label = f"高效率组 {i+1}"
                else:
                    if center['heart_rate'] > centers_df['heart_rate'].mean():
                        label = f"耐力组 {i+1}"
                    else:
                        label = f"基础组 {i+1}"
            else:
                label = f"组别 {i+1}"
            cluster_labels.append(label)
        
        result = {
            'clusters': clusters,
            'cluster_centers': centers_df,
            'cluster_labels': cluster_labels,
            'silhouette_score': silhouette_avg,
            'feature_columns': available_columns
        }
        
        return result
    
    def injury_risk_prediction(self, df: pd.DataFrame) -> dict:
        """
        运动损伤风险预测（简化版）
        
        Args:
            df: 数据框
            
        Returns:
            dict: 风险预测结果
        """
        if 'heart_rate' not in df.columns or 'speed' not in df.columns:
            return {}
        
        # 创建风险特征
        df_risk = df.copy()
        
        # 计算心率变异性
        if 'athlete_id' in df.columns:
            df_risk['hr_variability'] = df_risk.groupby('athlete_id')['heart_rate'].transform(
                lambda x: x.rolling(window=5, min_periods=1).std()
            )
        else:
            df_risk['hr_variability'] = df_risk['heart_rate'].rolling(window=5, min_periods=1).std()
        
        # 计算速度变化率
        df_risk['speed_change'] = df_risk['speed'].diff().abs()
        
        # 定义高风险条件（简化规则）
        high_risk_conditions = (
            (df_risk['heart_rate'] > df_risk['heart_rate'].quantile(0.9)) |
            (df_risk['hr_variability'] > df_risk['hr_variability'].quantile(0.9)) |
            (df_risk['speed_change'] > df_risk['speed_change'].quantile(0.9))
        )
        
        df_risk['risk_level'] = high_risk_conditions.astype(int)
        
        # 统计风险分布
        risk_stats = {
            'high_risk_percentage': (df_risk['risk_level'] == 1).mean() * 100,
            'total_samples': len(df_risk),
            'high_risk_samples': (df_risk['risk_level'] == 1).sum()
        }
        
        # 按运动员统计风险
        if 'athlete_id' in df.columns:
            athlete_risk = df_risk.groupby('athlete_id')['risk_level'].agg([
                'mean', 'sum', 'count'
            ]).round(3)
            athlete_risk.columns = ['risk_percentage', 'high_risk_count', 'total_count']
            risk_stats['athlete_risk'] = athlete_risk
        
        return risk_stats
    
    def prophet_forecast(self, df: pd.DataFrame, metric: str = 'speed', periods: int = 24) -> dict:
        """
        使用Prophet进行时间序列预测
        
        Args:
            df: 数据框
            metric: 预测的指标
            periods: 预测期数
            
        Returns:
            dict: 预测结果
        """
        if not PROPHET_AVAILABLE:
            return {'error': 'Prophet库未安装，无法进行时间序列预测'}
        
        if 'timestamp' not in df.columns or metric not in df.columns:
            return {'error': f'缺少必要的列: timestamp 或 {metric}'}
        
        try:
            # 准备Prophet数据格式
            prophet_df = df[['timestamp', metric]].copy()
            prophet_df.columns = ['ds', 'y']
            prophet_df = prophet_df.dropna()
            
            if len(prophet_df) < 10:
                return {'error': '数据点太少，无法进行预测'}
            
            # 创建并训练模型
            model = Prophet(
                daily_seasonality=True,
                weekly_seasonality=False,
                yearly_seasonality=False
            )
            model.fit(prophet_df)
            
            # 创建未来时间点
            future = model.make_future_dataframe(periods=periods, freq='H')
            
            # 进行预测
            forecast = model.predict(future)
            
            result = {
                'forecast': forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']],
                'model': model,
                'metric': metric,
                'periods': periods
            }
            
            return result
            
        except Exception as e:
            return {'error': f'预测失败: {str(e)}'}
    
    def performance_trends(self, df: pd.DataFrame) -> dict:
        """
        分析运动表现趋势
        
        Args:
            df: 数据框
            
        Returns:
            dict: 趋势分析结果
        """
        if 'timestamp' not in df.columns:
            return {}
        
        trends = {}
        numeric_columns = ['speed', 'heart_rate', 'power']
        
        for metric in numeric_columns:
            if metric in df.columns:
                trend_result = self.time_series_analysis(df, metric)
                if trend_result:
                    trends[metric] = trend_result
        
        return trends
    
    def calculate_efficiency_metrics(self, df: pd.DataFrame) -> dict:
        """
        计算运动效率指标
        
        Args:
            df: 数据框
            
        Returns:
            dict: 效率指标
        """
        metrics = {}
        
        # 速度-心率效率
        if 'speed' in df.columns and 'heart_rate' in df.columns:
            metrics['speed_hr_efficiency'] = (df['speed'] / df['heart_rate']).mean()
        
        # 功率-心率效率
        if 'power' in df.columns and 'heart_rate' in df.columns:
            metrics['power_hr_efficiency'] = (df['power'] / df['heart_rate']).mean()
        
        # 速度-功率效率
        if 'speed' in df.columns and 'power' in df.columns:
            power_nonzero = df[df['power'] > 0]['power']
            speed_nonzero = df[df['power'] > 0]['speed']
            if len(power_nonzero) > 0:
                metrics['speed_power_efficiency'] = (speed_nonzero / power_nonzero).mean()
        
        return metrics