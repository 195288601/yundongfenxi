import pandas as pd
import numpy as np
import streamlit as st
from typing import Optional, Tuple
import io

class DataLoader:
    """数据加载和清洗类"""
    
    def __init__(self):
        self.required_columns = [
            'timestamp', 'athlete_id', 'speed', 'heart_rate', 
            'x_position', 'y_position', 'power'
        ]
    
    def load_file(self, uploaded_file) -> Optional[pd.DataFrame]:
        """
        加载上传的文件
        
        Args:
            uploaded_file: Streamlit上传的文件对象
            
        Returns:
            pd.DataFrame: 加载的数据框，如果失败返回None
        """
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            elif uploaded_file.name.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(uploaded_file)
            else:
                st.error("不支持的文件格式！请上传CSV或Excel文件。")
                return None
            
            return df
        except Exception as e:
            st.error(f"文件加载失败：{str(e)}")
            return None
    
    def load_csv_data(self, file_path: str) -> Optional[pd.DataFrame]:
        """
        从文件路径加载CSV数据
        
        Args:
            file_path: CSV文件路径
            
        Returns:
            pd.DataFrame: 加载的数据框，如果失败返回None
        """
        try:
            df = pd.read_csv(file_path)
            return df
        except FileNotFoundError:
            # 如果文件不存在，返回None，让调用方生成示例数据
            return None
        except Exception as e:
            st.error(f"CSV文件加载失败：{str(e)}")
            return None
    
    def validate_data(self, df: pd.DataFrame) -> Tuple[bool, list]:
        """
        验证数据格式
        
        Args:
            df: 数据框
            
        Returns:
            Tuple[bool, list]: (是否验证通过, 缺失的列名列表)
        """
        missing_columns = []
        for col in self.required_columns:
            if col not in df.columns:
                missing_columns.append(col)
        
        return len(missing_columns) == 0, missing_columns
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        清洗数据
        
        Args:
            df: 原始数据框
            
        Returns:
            pd.DataFrame: 清洗后的数据框
        """
        df_clean = df.copy()
        
        # 转换时间戳
        try:
            df_clean['timestamp'] = pd.to_datetime(df_clean['timestamp'])
        except:
            st.warning("时间戳格式转换失败，请检查timestamp列格式")
        
        # 处理数值列
        numeric_columns = ['speed', 'heart_rate', 'x_position', 'y_position', 'power']
        for col in numeric_columns:
            if col in df_clean.columns:
                df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
        
        # 处理缺失值
        initial_rows = len(df_clean)
        
        # 删除关键列全为空的行
        df_clean = df_clean.dropna(subset=['athlete_id', 'timestamp'])
        
        # 对数值列进行插值处理
        for col in numeric_columns:
            if col in df_clean.columns:
                df_clean[col] = df_clean[col].interpolate(method='linear')
        
        # 处理异常值（使用IQR方法）
        df_clean = self._remove_outliers(df_clean, numeric_columns)
        
        final_rows = len(df_clean)
        if initial_rows != final_rows:
            st.info(f"数据清洗完成：删除了 {initial_rows - final_rows} 行异常数据")
        
        return df_clean
    
    def _remove_outliers(self, df: pd.DataFrame, columns: list) -> pd.DataFrame:
        """
        使用IQR方法移除异常值
        
        Args:
            df: 数据框
            columns: 需要处理的列名列表
            
        Returns:
            pd.DataFrame: 处理后的数据框
        """
        df_clean = df.copy()
        
        for col in columns:
            if col in df_clean.columns and df_clean[col].dtype in ['int64', 'float64']:
                Q1 = df_clean[col].quantile(0.25)
                Q3 = df_clean[col].quantile(0.75)
                IQR = Q3 - Q1
                
                # 定义异常值边界
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                
                # 移除异常值
                df_clean = df_clean[
                    (df_clean[col] >= lower_bound) & 
                    (df_clean[col] <= upper_bound)
                ]
        
        return df_clean
    
    def get_data_summary(self, df: pd.DataFrame) -> dict:
        """
        获取数据摘要信息
        
        Args:
            df: 数据框
            
        Returns:
            dict: 数据摘要信息
        """
        summary = {
            'total_rows': len(df),
            'total_athletes': df['athlete_id'].nunique() if 'athlete_id' in df.columns else 0,
            'date_range': None,
            'missing_values': df.isnull().sum().to_dict()
        }
        
        if 'timestamp' in df.columns:
            try:
                summary['date_range'] = {
                    'start': df['timestamp'].min(),
                    'end': df['timestamp'].max()
                }
            except:
                pass
        
        return summary
    
    def filter_data(self, df: pd.DataFrame, 
                   athlete_ids: list = None,
                   date_range: tuple = None) -> pd.DataFrame:
        """
        根据条件筛选数据
        
        Args:
            df: 数据框
            athlete_ids: 运动员ID列表
            date_range: 日期范围元组 (start_date, end_date)
            
        Returns:
            pd.DataFrame: 筛选后的数据框
        """
        filtered_df = df.copy()
        
        # 按运动员ID筛选
        if athlete_ids and 'athlete_id' in filtered_df.columns:
            filtered_df = filtered_df[filtered_df['athlete_id'].isin(athlete_ids)]
        
        # 按日期范围筛选
        if date_range and 'timestamp' in filtered_df.columns:
            start_date, end_date = date_range
            filtered_df = filtered_df[
                (filtered_df['timestamp'] >= start_date) & 
                (filtered_df['timestamp'] <= end_date)
            ]
        
        return filtered_df

def create_sample_data() -> pd.DataFrame:
    """
    创建示例数据用于演示
    
    Returns:
        pd.DataFrame: 示例数据框
    """
    np.random.seed(42)
    
    # 生成时间序列
    dates = pd.date_range('2024-01-01', periods=1000, freq='1min')
    
    # 生成运动员数据
    athletes = ['A001', 'A002', 'A003', 'A004', 'A005']
    
    data = []
    for i, timestamp in enumerate(dates):
        athlete_id = np.random.choice(athletes)
        
        # 模拟运动数据
        base_speed = np.random.normal(15, 3)  # 基础速度
        speed = max(0, base_speed + np.sin(i/50) * 2)  # 添加周期性变化
        
        heart_rate = np.random.normal(150, 20)  # 心率
        heart_rate = max(60, min(200, heart_rate))  # 限制在合理范围
        
        # 模拟运动轨迹
        x_pos = np.random.normal(50, 20) + np.sin(i/100) * 10
        y_pos = np.random.normal(50, 20) + np.cos(i/100) * 10
        
        # 功率与速度相关
        power = speed * 10 + np.random.normal(0, 20)
        power = max(0, power)
        
        data.append({
            'timestamp': timestamp,
            'athlete_id': athlete_id,
            'speed': round(speed, 2),
            'heart_rate': int(heart_rate),
            'x_position': round(x_pos, 2),
            'y_position': round(y_pos, 2),
            'power': round(power, 2)
        })
    
    return pd.DataFrame(data)