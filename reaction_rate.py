import numpy as np
from abc import ABC, abstractmethod
from typing import Dict, List


class ReactionRateCalculator(ABC):
    """
    反应速率计算器的抽象基类
    """
    
    def __init__(self, temperature: float):
        self.T = temperature  # 温度，单位：K
        self.R = 8.31446  # 气体常数，单位：J/(mol·K)
        self.k_B = 1.380649e-23  # 玻尔兹曼常数，单位：J/K（2018 CODATA 精确值）
        self.h = 6.62607015e-34  # 普朗克常数，单位：J·s（精确值，定义千克的基准）
    
    @abstractmethod
    def calculate_rate(self, free_energy_barrier: float, reactants: List[str], products: List[str]) -> float:
        """
        计算反应速率
        
        Args:
            free_energy_barrier: 自由能垒，单位：kJ/mol
            reactants: 反应物列表
            products: 生成物列表
            
        Returns:
            反应速率常数
        """
        pass


class GasPhaseRateCalculator(ReactionRateCalculator):
    """
    气相反应速率计算器
    
    使用阿伦尼乌斯方程计算反应速率：k = (k_B * T / h) * (R * T / 1)**delta_n * exp(-ΔG/(k_B * T))
    其中考虑了反应前后分子数变化的影响
    说明：
        - k_B: 玻尔兹曼常数 (J/K)
        - h: 普朗克常数 (J·s)
        - R: 气体常数 (J/(mol·K))
        - T: 温度 (K)
        - delta_n: 产物分子数 - 反应物分子数（假设各物种计量数均为1）
        - ΔG: 自由能垒 (J/mol)
    """
    
    def __init__(self, temperature: float):
        super().__init__(temperature)
    
    def calculate_rate(self, free_energy_barrier: float, reactants: List[str], products: List[str]) -> float:
        """
        计算反应速率常数
        
        Args:
            free_energy_barrier: 自由能垒，单位：kJ/mol
            reactants: 反应物列表（每个元素为1个物种，计量数默认1）
            products: 产物列表（每个元素为1个物种，计量数默认1）
            
        Returns:
            float: 反应速率常数（单位随 delta_n 变化，如 delta_n=0 时为 1/s）
        """
        # 1. 单位转换：自由能垒从 kJ/mol 转为 J/mol
        delta_G = free_energy_barrier * 1000  # 结果单位：J/mol
        
        # 2. 计算 delta_n（反应前后分子数变化）
        delta_n = len(products) - len(reactants)

        # 3. 计算公式中各项
        pre_factor1 = self.k_B * self.T / self.h
        pre_factor2 = (self.R * self.T) ** delta_n
        exp_term = np.exp(-delta_G / (self.R * self.T))

        # 4. 按公式计算最终速率常数
        reaction_rate = pre_factor1 * pre_factor2 * exp_term
        
        return reaction_rate


class LiquidPhaseRateCalculator(ReactionRateCalculator):
    """
    液相反应速率计算器
    
    考虑了溶剂效应和分子扩散的影响
    """
    
    def __init__(self, temperature: float):
        super().__init__(temperature)
    
    def calculate_rate(self, free_energy_barrier: float, reactants: List[str], products: List[str]) -> float:
        """
        计算反应速率
        
        Args:
            free_energy_barrier: 自由能垒，单位：kJ/mol
            reactants: 反应物（或需要消耗的物种）列表
            products: 产物列表（每个元素为1个物种，计量数默认1）
            
        Returns:
            float: 反应速率常数（单位随 delta_n 变化，如 delta_n=0 时为 1/s）
        """
        # 1. 单位转换：自由能垒从 kJ/mol 转为 J/mol
        delta_G = free_energy_barrier * 1000  # 结果单位：J/mol

        # 2. 计算公式中各项
        pre_factor1 = self.k_B * self.T / self.h
        exp_term = np.exp(-delta_G / (self.R * self.T))

        # 3. 按公式计算最终速率常数
        reaction_rate = pre_factor1 * exp_term
        
        return reaction_rate


def create_rate_calculator(phase: str, temperature: float) -> ReactionRateCalculator:
    """
    创建反应速率计算器
    
    Args:
        phase: 反应相态，'gas' 或 'liquid'
        temperature: 温度，单位：K
        
    Returns:
        反应速率计算器实例
    """
    if phase.lower() == 'gas':
        return GasPhaseRateCalculator(temperature)
    elif phase.lower() == 'liquid':
        return LiquidPhaseRateCalculator(temperature)
    else:
        raise ValueError(f"不支持的相态: {phase}，请选择 'gas' 或 'liquid'")
