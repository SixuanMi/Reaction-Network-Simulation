import numpy as np
import pandas as pd
from typing import Dict, List, Tuple
from reaction_network import ReactionNetwork
from reaction_rate import ReactionRateCalculator


class KineticSimulator:
    """
    化学反应动力学模拟器
    
    Attributes:
        network: 反应网络对象
        rate_calculator: 反应速率计算器
        time_step: 时间步长
        concentrations: 当前浓度状态
        concentration_history: 浓度历史记录
    """
    
    def __init__(self, network: ReactionNetwork, rate_calculator: ReactionRateCalculator, time_step: float = 1e-6):
        self.network = network
        self.rate_calculator = rate_calculator
        self.time_step = time_step  # 时间步长
        self.concentrations = network.get_initial_concentrations()
        self.concentration_history = [self.concentrations.copy()]
        self.time_points = [0.0]
    
    def _calculate_reaction_contributions(self) -> Dict[str, float]:
        """
        计算所有反应对各物种浓度的贡献
        
        Returns:
            各物种的浓度变化率
        """
        contributions = {species: 0.0 for species in self.network.get_all_species()}
        
        for i in range(self.network.get_num_reactions()):
            reactants = self.network.get_reactants(i)
            products = self.network.get_products(i)
            free_energy_barrier = self.network.get_free_energy_barrier(i)
            
            # 计算反应速率
            forward_rate = self.rate_calculator.calculate_rate(free_energy_barrier, reactants, products)
            
            # 计算反应速率：速率常数 * 所有反应物浓度的乘积
            reaction_rate = forward_rate
            for reactant in reactants:
                reaction_rate *= self.concentrations[reactant] / 100.0  # 转换为分数
            
            # 更新各物种的贡献
            # 反应物减少
            for reactant in reactants:
                contributions[reactant] -= reaction_rate
            
            # 生成物增加
            for product in products:
                contributions[product] += reaction_rate
        
        return contributions
    
    def step(self) -> bool:
        """
        执行一步模拟
        
        Returns:
            是否成功执行
        """
        # 计算所有反应的贡献
        contributions = self._calculate_reaction_contributions()
        
        # 更新浓度
        new_concentrations = {}
        for species in self.concentrations:
            # 计算新浓度
            delta = contributions[species] * self.time_step
            new_concentration = self.concentrations[species] + delta
            
            # 确保浓度非负
            if new_concentration < 0:
                new_concentration = 0.0
            
            new_concentrations[species] = new_concentration
        
        # 归一化到100%
        total_concentration = sum(new_concentrations.values())
        if total_concentration > 0:
            normalization_factor = 100.0 / total_concentration
            for species in new_concentrations:
                new_concentrations[species] *= normalization_factor
        
        # 更新状态
        self.concentrations = new_concentrations
        self.concentration_history.append(self.concentrations.copy())
        self.time_points.append(self.time_points[-1] + self.time_step)
        
        return True
    
    def run(self, steps: int) -> bool:
        """
        Run multiple simulation steps
        
        Args:
            steps: Number of simulation steps
            
        Returns:
            Whether the simulation was successful
        """
        print(f"Starting simulation with {steps} steps")
        
        for i in range(steps):
            if not self.step():
                print(f"Simulation failed at step {i+1}")
                return False
            
            # Print progress periodically
            if (i + 1) % (steps // 10) == 0 or i == steps - 1:
                progress = (i + 1) / steps * 100
                print(f"Simulation progress: {progress:.1f}%")
        
        print("Simulation completed")
        return True
    
    def get_current_concentrations(self) -> Dict[str, float]:
        """获取当前浓度"""
        return self.concentrations.copy()
    
    def get_concentration_history(self) -> pd.DataFrame:
        """
        获取浓度历史记录
        
        Returns:
            浓度历史数据框，行：时间点，列：物种
        """
        history_df = pd.DataFrame(self.concentration_history, index=self.time_points)
        return history_df
    
    def save_concentration_history_to_csv(self, file_path: str):
        """
        Save concentration history to CSV file
        
        Args:
            file_path: Output file path
        """
        history_df = self.get_concentration_history()
        history_df.to_csv(file_path, index_label='Time')
    
    def save_final_final_concentrations_to_csv(self, file_path: str):
        """
        Save final concentrations to CSV file
        
        Args:
            file_path: Output file path
        """
        final_concentrations = self.get_current_concentrations()
        df = pd.DataFrame({
            'species_name': list(final_concentrations.keys()),
            'initial_concentration': list(final_concentrations.values())
        })
        df.to_csv(file_path, index=False)
