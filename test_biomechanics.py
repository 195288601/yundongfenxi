#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试生物力学分析功能
"""

import pandas as pd
import numpy as np
from biomechanics import BiomechanicsAnalyzer

def test_biomechanics_analysis():
    """测试生物力学分析功能"""
    print("开始测试生物力学分析功能...")
    
    # 加载示例数据
    try:
        data = pd.read_csv('sample_data/sports_sample_data.csv')
        print(f"成功加载数据，共 {len(data)} 行")
        print(f"数据列: {list(data.columns)}")
        print(f"数据预览:\n{data.head()}")
    except Exception as e:
        print(f"加载数据失败: {e}")
        return
    
    # 创建分析器
    analyzer = BiomechanicsAnalyzer()
    
    # 测试运动效率分析
    print("\n=== 测试运动效率分析 ===")
    try:
        efficiency_result = analyzer.analyze_movement_efficiency(data)
        print(f"运动效率分析结果: {efficiency_result}")
        
        if efficiency_result and 'overall_efficiency' in efficiency_result:
            overall_eff = efficiency_result['overall_efficiency']
            print(f"综合运动效率: {overall_eff:.2f}%")
        else:
            print("运动效率分析失败或返回空结果")
    except Exception as e:
        print(f"运动效率分析出错: {e}")
    
    # 测试步态分析
    print("\n=== 测试步态分析 ===")
    try:
        gait_result = analyzer.analyze_gait_pattern(data)
        print(f"步态分析结果: {gait_result}")
        
        if gait_result and 'gait_cycles' in gait_result:
            cycles = gait_result['gait_cycles']
            print(f"检测到步态周期数: {cycles}")
        else:
            print("步态分析失败或返回空结果")
    except Exception as e:
        print(f"步态分析出错: {e}")
    
    # 测试功率分布分析
    print("\n=== 测试功率分布分析 ===")
    try:
        power_result = analyzer.analyze_power_distribution(data)
        print(f"功率分布分析结果: {power_result}")
    except Exception as e:
        print(f"功率分布分析出错: {e}")
    
    print("\n测试完成!")

if __name__ == "__main__":
    test_biomechanics_analysis()