"""
营养建议系统模块
基于运动数据和个人信息提供个性化营养建议
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json

class NutritionAdvisor:
    def __init__(self):
        # 基础代谢率计算常数
        self.bmr_constants = {
            'male': {'weight': 13.397, 'height': 4.799, 'age': 5.677, 'constant': 88.362},
            'female': {'weight': 9.247, 'height': 3.098, 'age': 4.330, 'constant': 447.593}
        }
        
        # 运动强度系数
        self.activity_factors = {
            'low': 1.2,      # 低强度
            'moderate': 1.55, # 中等强度
            'high': 1.725,   # 高强度
            'very_high': 1.9 # 极高强度
        }
        
        # 营养素需求比例
        self.macro_ratios = {
            'endurance': {'carbs': 0.55, 'protein': 0.20, 'fat': 0.25},
            'strength': {'carbs': 0.45, 'protein': 0.30, 'fat': 0.25},
            'mixed': {'carbs': 0.50, 'protein': 0.25, 'fat': 0.25}
        }
    
    def calculate_energy_needs(self, athlete_profile, training_data):
        """计算能量需求"""
        try:
            # 基础代谢率计算
            bmr = self._calculate_bmr(athlete_profile)
            
            # 运动消耗计算
            exercise_expenditure = self._calculate_exercise_expenditure(training_data, athlete_profile)
            
            # 总能量需求
            total_energy_needs = bmr + exercise_expenditure
            
            # 根据训练目标调整
            if athlete_profile.get('goal') == 'weight_loss':
                total_energy_needs *= 0.85  # 减少15%
            elif athlete_profile.get('goal') == 'weight_gain':
                total_energy_needs *= 1.15  # 增加15%
            
            return {
                'bmr': bmr,
                'exercise_expenditure': exercise_expenditure,
                'total_daily_energy': total_energy_needs,
                'energy_breakdown': self._breakdown_energy_sources(training_data)
            }, None
            
        except Exception as e:
            return None, f"能量需求计算失败: {str(e)}"
    
    def generate_macro_recommendations(self, energy_needs, athlete_profile, training_data):
        """生成宏量营养素建议"""
        try:
            total_calories = energy_needs['total_daily_energy']
            
            # 确定训练类型
            training_type = self._determine_training_type(training_data)
            
            # 获取宏量营养素比例
            ratios = self.macro_ratios[training_type]
            
            # 计算各营养素需求
            carb_calories = total_calories * ratios['carbs']
            protein_calories = total_calories * ratios['protein']
            fat_calories = total_calories * ratios['fat']
            
            # 转换为克数
            carb_grams = carb_calories / 4  # 1g碳水 = 4卡路里
            protein_grams = protein_calories / 4  # 1g蛋白质 = 4卡路里
            fat_grams = fat_calories / 9  # 1g脂肪 = 9卡路里
            
            # 根据体重调整蛋白质需求
            weight = athlete_profile.get('weight', 70)
            if training_type == 'strength':
                protein_per_kg = 2.0  # 力量训练
            elif training_type == 'endurance':
                protein_per_kg = 1.6  # 耐力训练
            else:
                protein_per_kg = 1.8  # 混合训练
            
            recommended_protein = weight * protein_per_kg
            protein_grams = max(protein_grams, recommended_protein)
            
            return {
                'total_calories': total_calories,
                'carbohydrates': {
                    'grams': carb_grams,
                    'calories': carb_grams * 4,
                    'percentage': (carb_grams * 4 / total_calories) * 100
                },
                'protein': {
                    'grams': protein_grams,
                    'calories': protein_grams * 4,
                    'percentage': (protein_grams * 4 / total_calories) * 100,
                    'per_kg_bodyweight': protein_grams / weight
                },
                'fat': {
                    'grams': fat_grams,
                    'calories': fat_grams * 9,
                    'percentage': (fat_grams * 9 / total_calories) * 100
                },
                'training_type': training_type
            }, None
            
        except Exception as e:
            return None, f"宏量营养素建议生成失败: {str(e)}"
    
    def generate_hydration_plan(self, training_data, athlete_profile, environmental_conditions=None):
        """生成水分补充计划"""
        try:
            # 基础水分需求 (ml/kg体重)
            base_hydration = 35  # ml/kg
            weight = athlete_profile.get('weight', 70)
            base_fluid_needs = base_hydration * weight
            
            # 运动额外水分需求
            exercise_duration = len(training_data) / 60  # 假设每分钟一个数据点
            
            # 根据运动强度计算出汗率
            avg_hr = training_data['心率'].mean() if '心率' in training_data.columns else 140
            sweat_rate = self._calculate_sweat_rate(avg_hr, exercise_duration, environmental_conditions)
            
            # 总水分需求
            total_fluid_needs = base_fluid_needs + sweat_rate
            
            # 电解质需求
            electrolyte_needs = self._calculate_electrolyte_needs(sweat_rate, exercise_duration)
            
            # 补水时间安排
            hydration_schedule = self._create_hydration_schedule(total_fluid_needs, exercise_duration)
            
            return {
                'base_fluid_needs': base_fluid_needs,
                'exercise_fluid_needs': sweat_rate,
                'total_daily_fluid': total_fluid_needs,
                'electrolyte_needs': electrolyte_needs,
                'hydration_schedule': hydration_schedule,
                'hydration_tips': self._generate_hydration_tips(training_data)
            }, None
            
        except Exception as e:
            return None, f"水分补充计划生成失败: {str(e)}"
    
    def generate_meal_timing_plan(self, training_schedule, macro_recommendations):
        """生成用餐时间安排"""
        try:
            total_calories = macro_recommendations['total_calories']
            
            # 餐次分配
            meal_distribution = {
                'breakfast': 0.25,
                'pre_workout': 0.15,
                'post_workout': 0.20,
                'lunch': 0.20,
                'dinner': 0.15,
                'snacks': 0.05
            }
            
            # 各餐营养分配
            meal_plan = {}
            
            for meal, ratio in meal_distribution.items():
                meal_calories = total_calories * ratio
                
                if meal == 'pre_workout':
                    # 训练前：高碳水，低脂肪，适量蛋白质
                    meal_plan[meal] = {
                        'calories': meal_calories,
                        'carbs': meal_calories * 0.70 / 4,
                        'protein': meal_calories * 0.20 / 4,
                        'fat': meal_calories * 0.10 / 9,
                        'timing': '训练前1-2小时',
                        'foods': ['香蕉', '燕麦', '全麦面包', '蜂蜜']
                    }
                elif meal == 'post_workout':
                    # 训练后：高碳水，高蛋白质
                    meal_plan[meal] = {
                        'calories': meal_calories,
                        'carbs': meal_calories * 0.60 / 4,
                        'protein': meal_calories * 0.30 / 4,
                        'fat': meal_calories * 0.10 / 9,
                        'timing': '训练后30分钟内',
                        'foods': ['蛋白粉', '巧克力牛奶', '鸡胸肉', '米饭']
                    }
                else:
                    # 其他餐次：均衡营养
                    meal_plan[meal] = {
                        'calories': meal_calories,
                        'carbs': meal_calories * 0.50 / 4,
                        'protein': meal_calories * 0.25 / 4,
                        'fat': meal_calories * 0.25 / 9,
                        'timing': self._get_meal_timing(meal),
                        'foods': self._get_meal_foods(meal)
                    }
            
            return {
                'meal_plan': meal_plan,
                'eating_principles': self._generate_eating_principles(),
                'food_timing_tips': self._generate_timing_tips()
            }, None
            
        except Exception as e:
            return None, f"用餐时间安排生成失败: {str(e)}"
    
    def generate_supplement_recommendations(self, athlete_profile, training_data, macro_recommendations):
        """生成补剂建议"""
        try:
            supplements = {}
            
            # 基础补剂
            supplements['基础补剂'] = {
                'multivitamin': {
                    'name': '复合维生素',
                    'dosage': '每日1粒',
                    'timing': '早餐后',
                    'purpose': '补充基础维生素矿物质'
                },
                'omega3': {
                    'name': 'Omega-3鱼油',
                    'dosage': '1000mg EPA+DHA',
                    'timing': '随餐服用',
                    'purpose': '抗炎，心血管健康'
                }
            }
            
            # 根据训练类型推荐
            training_type = self._determine_training_type(training_data)
            
            if training_type == 'strength':
                supplements['力量训练补剂'] = {
                    'creatine': {
                        'name': '肌酸',
                        'dosage': '3-5g/天',
                        'timing': '训练后',
                        'purpose': '提高爆发力和肌肉量'
                    },
                    'whey_protein': {
                        'name': '乳清蛋白',
                        'dosage': '25-30g',
                        'timing': '训练后30分钟内',
                        'purpose': '促进肌肉恢复和生长'
                    }
                }
            
            elif training_type == 'endurance':
                supplements['耐力训练补剂'] = {
                    'bcaa': {
                        'name': '支链氨基酸',
                        'dosage': '10-15g',
                        'timing': '训练前中后',
                        'purpose': '减少肌肉分解，延缓疲劳'
                    },
                    'electrolytes': {
                        'name': '电解质补充剂',
                        'dosage': '按产品说明',
                        'timing': '长时间训练中',
                        'purpose': '维持电解质平衡'
                    }
                }
            
            # 根据个人需求添加
            if athlete_profile.get('goal') == 'weight_loss':
                supplements['减脂补剂'] = {
                    'l_carnitine': {
                        'name': '左旋肉碱',
                        'dosage': '2-3g',
                        'timing': '训练前30分钟',
                        'purpose': '促进脂肪燃烧'
                    }
                }
            
            # 恢复补剂
            if self._assess_recovery_needs(training_data):
                supplements['恢复补剂'] = {
                    'magnesium': {
                        'name': '镁',
                        'dosage': '400mg',
                        'timing': '睡前',
                        'purpose': '改善睡眠质量，肌肉放松'
                    },
                    'zinc': {
                        'name': '锌',
                        'dosage': '15mg',
                        'timing': '空腹',
                        'purpose': '免疫支持，组织修复'
                    }
                }
            
            return {
                'supplements': supplements,
                'safety_notes': self._generate_supplement_safety_notes(),
                'interaction_warnings': self._generate_interaction_warnings()
            }, None
            
        except Exception as e:
            return None, f"补剂建议生成失败: {str(e)}"
    
    def assess_nutritional_status(self, athlete_profile, recent_performance_data):
        """评估营养状态"""
        try:
            assessment = {}
            
            # 能量平衡评估
            energy_balance = self._assess_energy_balance(athlete_profile, recent_performance_data)
            assessment['energy_balance'] = energy_balance
            
            # 恢复状态评估
            recovery_status = self._assess_recovery_status(recent_performance_data)
            assessment['recovery_status'] = recovery_status
            
            # 水合状态评估
            hydration_status = self._assess_hydration_status(recent_performance_data)
            assessment['hydration_status'] = hydration_status
            
            # 营养缺陷风险
            deficiency_risks = self._assess_deficiency_risks(athlete_profile, recent_performance_data)
            assessment['deficiency_risks'] = deficiency_risks
            
            # 综合评分
            overall_score = self._calculate_nutrition_score(assessment)
            assessment['overall_score'] = overall_score
            
            # 改善建议
            improvement_suggestions = self._generate_improvement_suggestions(assessment)
            assessment['improvement_suggestions'] = improvement_suggestions
            
            return assessment, None
            
        except Exception as e:
            return None, f"营养状态评估失败: {str(e)}"
    
    def generate_nutrition_plan(self, athlete_profile):
        """生成完整的营养计划"""
        try:
            # 创建模拟训练数据用于计算
            training_data = pd.DataFrame({
                'heart_rate': [150, 160, 155, 165, 170],
                'speed': [10, 12, 11, 13, 14],
                'power': [200, 220, 210, 230, 240],
                'duration': [60, 45, 50, 40, 35]
            })
            
            # 计算能量需求
            energy_needs = self.calculate_energy_needs(athlete_profile, training_data)
            
            # 生成宏量营养素建议
            macro_recommendations = self.generate_macro_recommendations(energy_needs, athlete_profile, training_data)
            
            # 生成水分补充计划
            hydration_plan = self.generate_hydration_plan(training_data, athlete_profile)
            
            # 生成补剂建议
            supplement_recommendations = self.generate_supplement_recommendations(athlete_profile, training_data, macro_recommendations)
            
            # 评估营养状态
            nutritional_status = self.assess_nutritional_status(athlete_profile, training_data)
            
            # 整合营养计划
            nutrition_plan = {
                'total_calories': energy_needs.get('total_daily_energy', 2500),
                'protein': macro_recommendations.get('protein_grams', 120),
                'carbs': macro_recommendations.get('carbs_grams', 300),
                'fat': macro_recommendations.get('fat_grams', 80),
                'energy_needs': energy_needs,
                'macro_recommendations': macro_recommendations,
                'hydration_plan': hydration_plan,
                'supplement_recommendations': supplement_recommendations,
                'nutritional_status': nutritional_status,
                'meal_timing': self.generate_meal_timing_plan({}, macro_recommendations)
            }
            
            return nutrition_plan
            
        except Exception as e:
            # 返回默认营养计划
            return {
                'total_calories': 2500,
                'protein': 120,
                'carbs': 300,
                'fat': 80,
                'energy_needs': {'total_daily_energy': 2500, 'bmr': 1800, 'exercise_expenditure': 700},
                'macro_recommendations': {
                    'protein_grams': 120,
                    'carbs_grams': 300,
                    'fat_grams': 80,
                    'protein_percentage': 20,
                    'carbs_percentage': 50,
                    'fat_percentage': 30
                },
                'hydration_plan': {
                    'daily_fluid_needs': 3000,
                    'pre_exercise': 500,
                    'during_exercise': 200,
                    'post_exercise': 600
                },
                'supplement_recommendations': {
                    'basic': ['维生素D', '镁', 'Omega-3'],
                    'performance': ['肌酸', 'β-丙氨酸'],
                    'recovery': ['蛋白粉', '谷氨酰胺']
                },
                'nutritional_status': {
                    'overall_score': 75,
                    'energy_balance': 'adequate',
                    'hydration_status': 'good',
                    'recovery_status': 'adequate'
                }
            }

    def _calculate_bmr(self, athlete_profile):
        """计算基础代谢率"""
        gender = athlete_profile.get('gender', 'male')
        weight = athlete_profile.get('weight', 70)
        height = athlete_profile.get('height', 175)
        age = athlete_profile.get('age', 25)
        
        constants = self.bmr_constants[gender]
        
        bmr = (constants['weight'] * weight + 
               constants['height'] * height - 
               constants['age'] * age + 
               constants['constant'])
        
        return bmr
    
    def _calculate_exercise_expenditure(self, training_data, athlete_profile):
        """计算运动消耗"""
        if len(training_data) == 0:
            return 0
        
        # 基于心率计算消耗
        hr_col = 'heart_rate' if 'heart_rate' in training_data.columns else '心率'
        if hr_col in training_data.columns:
            avg_hr = training_data[hr_col].mean()
            duration_hours = len(training_data) / 3600  # 假设每秒一个数据点
            
            # 简化的卡路里消耗计算
            weight = athlete_profile.get('weight', 70)
            age = athlete_profile.get('age', 25)
            
            # 男性和女性的不同计算公式
            if athlete_profile.get('gender', 'male') == 'male':
                calories = ((age * 0.2017) + (weight * 0.09036) + (avg_hr * 0.6309) - 55.0969) * duration_hours
            else:
                calories = ((age * 0.074) + (weight * 0.05741) + (avg_hr * 0.4472) - 20.4022) * duration_hours
            
            return max(0, calories)
        
        # 如果没有心率数据，使用默认估算
        duration_hours = len(training_data) / 3600
        return duration_hours * 400  # 每小时400卡路里的默认估算
    
    def _breakdown_energy_sources(self, training_data):
        """分解能量来源"""
        if '心率' not in training_data.columns:
            return {'aerobic': 70, 'anaerobic': 30}
        
        hr_data = training_data['心率']
        
        # 基于心率区间估算能量系统贡献
        aerobic_zone = len(hr_data[hr_data < 150]) / len(hr_data) * 100
        anaerobic_zone = len(hr_data[hr_data >= 150]) / len(hr_data) * 100
        
        return {
            'aerobic': aerobic_zone,
            'anaerobic': anaerobic_zone
        }
    
    def _determine_training_type(self, training_data):
        """确定训练类型"""
        if '功率' in training_data.columns and training_data['功率'].mean() > 200:
            return 'strength'
        elif '心率' in training_data.columns and training_data['心率'].mean() < 150:
            return 'endurance'
        else:
            return 'mixed'
    
    def _calculate_sweat_rate(self, avg_hr, duration_hours, environmental_conditions):
        """计算出汗率"""
        # 基础出汗率 (ml/hour)
        base_sweat_rate = 500
        
        # 心率调整
        hr_factor = 1 + (avg_hr - 120) / 100
        
        # 环境调整
        temp_factor = 1.0
        humidity_factor = 1.0
        
        if environmental_conditions:
            temp = environmental_conditions.get('temperature', 20)
            humidity = environmental_conditions.get('humidity', 50)
            
            if temp > 25:
                temp_factor = 1 + (temp - 25) * 0.05
            
            if humidity > 60:
                humidity_factor = 1 + (humidity - 60) * 0.01
        
        total_sweat = base_sweat_rate * hr_factor * temp_factor * humidity_factor * duration_hours
        
        return total_sweat
    
    def _calculate_electrolyte_needs(self, sweat_volume, duration_hours):
        """计算电解质需求"""
        # 每升汗液中的电解质含量 (mg)
        sodium_per_liter = 920
        potassium_per_liter = 200
        magnesium_per_liter = 36
        
        sweat_liters = sweat_volume / 1000
        
        return {
            'sodium': sodium_per_liter * sweat_liters,
            'potassium': potassium_per_liter * sweat_liters,
            'magnesium': magnesium_per_liter * sweat_liters
        }
    
    def _create_hydration_schedule(self, total_fluid_needs, exercise_duration):
        """创建补水时间表"""
        schedule = []
        
        # 训练前
        schedule.append({
            'time': '训练前2-3小时',
            'amount': '500-600ml',
            'type': '水'
        })
        
        schedule.append({
            'time': '训练前15-20分钟',
            'amount': '200-300ml',
            'type': '水或运动饮料'
        })
        
        # 训练中
        if exercise_duration > 1:
            schedule.append({
                'time': '训练中每15-20分钟',
                'amount': '150-250ml',
                'type': '运动饮料'
            })
        
        # 训练后
        schedule.append({
            'time': '训练后立即',
            'amount': '体重损失的150%',
            'type': '水和电解质'
        })
        
        return schedule
    
    def _generate_hydration_tips(self, training_data):
        """生成补水建议"""
        tips = [
            "监控尿液颜色判断水合状态",
            "训练前确保充分水合",
            "长时间训练需要补充电解质",
            "避免过度饮水导致低钠血症"
        ]
        
        if '心率' in training_data.columns and training_data['心率'].mean() > 160:
            tips.append("高强度训练时增加补水频率")
        
        return tips
    
    def _get_meal_timing(self, meal):
        """获取用餐时间"""
        timings = {
            'breakfast': '早上7-8点',
            'lunch': '中午12-1点',
            'dinner': '晚上6-7点',
            'snacks': '上午10点或下午3点'
        }
        return timings.get(meal, '适当时间')
    
    def _get_meal_foods(self, meal):
        """获取餐次食物建议"""
        foods = {
            'breakfast': ['燕麦', '鸡蛋', '牛奶', '水果'],
            'lunch': ['瘦肉', '米饭', '蔬菜', '豆类'],
            'dinner': ['鱼类', '红薯', '绿叶蔬菜', '坚果'],
            'snacks': ['酸奶', '坚果', '水果', '全麦饼干']
        }
        return foods.get(meal, ['均衡食物'])
    
    def _generate_eating_principles(self):
        """生成饮食原则"""
        return [
            "少食多餐，保持血糖稳定",
            "训练前后合理安排碳水化合物",
            "每餐包含优质蛋白质",
            "多吃新鲜蔬菜和水果",
            "控制加工食品摄入",
            "保持充足水分摄入"
        ]
    
    def _generate_timing_tips(self):
        """生成时间安排建议"""
        return [
            "训练前1-4小时进食正餐",
            "训练前30分钟可少量补充碳水",
            "训练后30分钟内补充蛋白质和碳水",
            "睡前3小时避免大量进食",
            "比赛日提前测试饮食安排"
        ]
    
    def _assess_recovery_needs(self, training_data):
        """评估恢复需求"""
        if '心率' not in training_data.columns:
            return False
        
        # 高强度训练比例
        high_intensity_ratio = len(training_data[training_data['心率'] > 170]) / len(training_data)
        
        return high_intensity_ratio > 0.3
    
    def _generate_supplement_safety_notes(self):
        """生成补剂安全提示"""
        return [
            "补剂不能替代均衡饮食",
            "使用前咨询医生或营养师",
            "注意产品质量和认证",
            "遵循推荐剂量，避免过量",
            "注意个人过敏反应"
        ]
    
    def _generate_interaction_warnings(self):
        """生成相互作用警告"""
        return [
            "咖啡因可能影响铁的吸收",
            "钙和铁不宜同时服用",
            "某些补剂可能影响药物效果",
            "高剂量维生素可能有副作用",
            "定期检查血液指标"
        ]
    
    def _assess_energy_balance(self, athlete_profile, performance_data):
        """评估能量平衡"""
        # 简化的能量平衡评估
        # 使用兼容的列名
        speed_col = 'speed' if 'speed' in performance_data.columns else '速度'
        
        if speed_col in performance_data.columns:
            recent_performance = performance_data[speed_col].tail(10).mean()
            baseline_performance = performance_data[speed_col].head(10).mean()
            
            performance_change = (recent_performance - baseline_performance) / baseline_performance * 100
            
            if performance_change < -5:
                return {"status": "能量不足", "score": 30, "recommendation": "增加卡路里摄入"}
            elif performance_change > 5:
                return {"status": "能量充足", "score": 90, "recommendation": "保持当前摄入"}
            else:
                return {"status": "能量平衡", "score": 70, "recommendation": "维持当前饮食"}
        
        return {"status": "无法评估", "score": 50, "recommendation": "需要更多数据"}
    
    def _assess_recovery_status(self, performance_data):
        """评估恢复状态"""
        if '心率' in performance_data.columns and len(performance_data) > 20:
            # 静息心率趋势
            recent_hr = performance_data['心率'].tail(10).mean()
            baseline_hr = performance_data['心率'].head(10).mean()
            
            hr_change = recent_hr - baseline_hr
            
            if hr_change > 10:
                return {"status": "恢复不足", "score": 30, "recommendation": "增加休息和营养支持"}
            elif hr_change < -5:
                return {"status": "恢复良好", "score": 90, "recommendation": "保持当前恢复策略"}
            else:
                return {"status": "恢复正常", "score": 70, "recommendation": "继续监控"}
        
        return {"status": "无法评估", "score": 50, "recommendation": "需要更多数据"}
    
    def _assess_hydration_status(self, performance_data):
        """评估水合状态"""
        # 基于心率和表现的简化评估
        hr_col = 'heart_rate' if 'heart_rate' in performance_data.columns else '心率'
        speed_col = 'speed' if 'speed' in performance_data.columns else '速度'
        
        if hr_col in performance_data.columns and speed_col in performance_data.columns:
            hr_speed_ratio = (performance_data[hr_col] / performance_data[speed_col]).mean()
            
            if hr_speed_ratio > 10:
                return {"status": "可能脱水", "score": 40, "recommendation": "增加水分摄入"}
            else:
                return {"status": "水合良好", "score": 80, "recommendation": "保持当前补水"}
        
        return {"status": "无法评估", "score": 50, "recommendation": "监控尿液颜色"}
    
    def _assess_deficiency_risks(self, athlete_profile, performance_data):
        """评估营养缺陷风险"""
        risks = []
        
        # 基于训练量评估
        if len(performance_data) > 100:  # 高训练量
            risks.append({"nutrient": "铁", "risk": "中等", "reason": "高训练量增加铁需求"})
            risks.append({"nutrient": "维生素D", "risk": "中等", "reason": "室内训练可能缺乏阳光"})
        
        # 基于性别评估
        if athlete_profile.get('gender') == 'female':
            risks.append({"nutrient": "铁", "risk": "高", "reason": "女性铁需求较高"})
            risks.append({"nutrient": "钙", "risk": "中等", "reason": "骨骼健康需求"})
        
        return risks
    
    def _calculate_nutrition_score(self, assessment):
        """计算营养综合评分"""
        scores = []
        
        for category, data in assessment.items():
            if isinstance(data, dict) and 'score' in data:
                scores.append(data['score'])
        
        if scores:
            overall_score = np.mean(scores)
            if overall_score >= 80:
                level = "优秀"
            elif overall_score >= 60:
                level = "良好"
            elif overall_score >= 40:
                level = "一般"
            else:
                level = "需改善"
            
            return {"score": overall_score, "level": level}
        
        return {"score": 50, "level": "无法评估"}
    
    def _generate_improvement_suggestions(self, assessment):
        """生成改善建议"""
        suggestions = []
        
        for category, data in assessment.items():
            if isinstance(data, dict) and 'recommendation' in data:
                suggestions.append(f"{category}: {data['recommendation']}")
        
        # 通用建议
        suggestions.extend([
            "定期进行营养状态评估",
            "保持饮食记录",
            "咨询专业营养师",
            "根据训练周期调整营养策略"
        ])
        
        return suggestions
    
    def create_meal_schedule(self, nutrition_plan):
        """创建用餐时间安排"""
        try:
            if not nutrition_plan:
                return self._get_default_meal_schedule()
            
            total_calories = nutrition_plan.get('total_calories', 2500)
            protein = nutrition_plan.get('protein', 150)
            carbs = nutrition_plan.get('carbs', 300)
            fat = nutrition_plan.get('fat', 80)
            
            # 创建一日用餐安排
            meal_schedule = [
                {
                    'time': '06:30',
                    'name': '早餐',
                    'calories': int(total_calories * 0.25),
                    'foods': ['燕麦粥', '鸡蛋', '牛奶', '香蕉'],
                    'notes': '提供充足的碳水化合物和蛋白质，为一天的训练做准备'
                },
                {
                    'time': '09:30',
                    'name': '训练前加餐',
                    'calories': int(total_calories * 0.10),
                    'foods': ['全麦面包', '蜂蜜', '咖啡'],
                    'notes': '训练前1-2小时摄入，提供快速能量'
                },
                {
                    'time': '12:00',
                    'name': '午餐',
                    'calories': int(total_calories * 0.30),
                    'foods': ['糙米饭', '鸡胸肉', '蔬菜沙拉', '橄榄油'],
                    'notes': '均衡的宏量营养素，支持训练恢复'
                },
                {
                    'time': '15:30',
                    'name': '训练后恢复餐',
                    'calories': int(total_calories * 0.15),
                    'foods': ['蛋白粉', '香蕉', '酸奶'],
                    'notes': '训练后30分钟内摄入，促进肌肉恢复'
                },
                {
                    'time': '18:30',
                    'name': '晚餐',
                    'calories': int(total_calories * 0.25),
                    'foods': ['三文鱼', '红薯', '西兰花', '坚果'],
                    'notes': '富含优质蛋白质和健康脂肪，支持夜间恢复'
                },
                {
                    'time': '21:00',
                    'name': '睡前加餐',
                    'calories': int(total_calories * 0.05),
                    'foods': ['酪蛋白', '杏仁'],
                    'notes': '缓释蛋白质，支持夜间肌肉合成'
                }
            ]
            
            return meal_schedule
            
        except Exception as e:
            return self._get_default_meal_schedule()
    
    def _get_default_meal_schedule(self):
        """获取默认用餐安排"""
        return [
            {
                'time': '07:00',
                'name': '早餐',
                'calories': 600,
                'foods': ['燕麦', '鸡蛋', '牛奶', '水果'],
                'notes': '营养均衡的早餐，为一天提供能量'
            },
            {
                'time': '12:00',
                'name': '午餐',
                'calories': 800,
                'foods': ['米饭', '瘦肉', '蔬菜', '汤'],
                'notes': '丰富的午餐，补充上午消耗的能量'
            },
            {
                'time': '15:30',
                'name': '下午茶',
                'calories': 200,
                'foods': ['酸奶', '坚果'],
                'notes': '适量加餐，维持血糖稳定'
            },
            {
                'time': '18:30',
                'name': '晚餐',
                'calories': 700,
                'foods': ['鱼肉', '蔬菜', '粗粮'],
                'notes': '清淡晚餐，有利于消化和睡眠'
            }
        ]