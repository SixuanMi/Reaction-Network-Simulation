import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional


class ReactionNetwork:
    """
    化学反应网络类，用于构建和管理反应网络结构
    
    Attributes:
        reactions: 反应列表，每个反应包含反应物、生成物和自由能垒
        species: 所有化学物种的集合
        initial_concentrations: 初始浓度字典
    """
    
    def __init__(self):
        self.reactions: List[Dict] = []
        self.species: set[str] = set()
        self.initial_concentrations: Dict[str, float] = {}
    
    def load_reactions_from_csv(self, file_path: str):
        """
        Load reaction network from CSV file
        
        Args:
            file_path: Path to CSV file with format:
                      reactant_a,reactant_b,product_c,product_d,free_energy_barrier
                      where b and d can be empty (indicating unimolecular reactions)
        """
        df = pd.read_csv(file_path)
        
        for _, row in df.iterrows():
            # 处理反应物
            reactants = []
            if pd.notna(row['reactant_a']):
                reactants.append(row['reactant_a'])
            if pd.notna(row['reactant_b']):
                reactants.append(row['reactant_b'])
            
            # 处理生成物
            products = []
            if pd.notna(row['product_c']):
                products.append(row['product_c'])
            if pd.notna(row['product_d']):
                products.append(row['product_d'])
            
            # 添加反应
            self.reactions.append({
                'reactants': reactants,
                'products': products,
                'free_energy_barrier': row['free_energy_barrier']
            })
            
            # 更新物种集合
            self.species.update(reactants)
            self.species.update(products)
    
    def load_initial_concentrations_from_csv(self, file_path: str):
        """
        Load initial concentrations from CSV file
        
        Args:
            file_path: Path to CSV file with format: species_name,initial_concentration
        """
        df = pd.read_csv(file_path)
        
        total_concentration = 0.0
        for _, row in df.iterrows():
            species_name = row['species_name']
            concentration = row['initial_concentration']
            self.initial_concentrations[species_name] = concentration
            total_concentration += concentration
        
        # Check if normalization to 100% is needed
        if not np.isclose(total_concentration, 100.0):
            print(f"Warning: Total initial concentration is {total_concentration:.2f}%, will automatically normalize to 100%")
            normalization_factor = 100.0 / total_concentration
            for species in self.initial_concentrations:
                self.initial_concentrations[species] *= normalization_factor
        
        # 为未指定初始浓度的物种设置为0
        for species in self.species:
            if species not in self.initial_concentrations:
                self.initial_concentrations[species] = 0.0
    
    def get_reactants(self, reaction_idx: int) -> List[str]:
        """获取指定反应的反应物"""
        return self.reactions[reaction_idx]['reactants']
    
    def get_products(self, reaction_idx: int) -> List[str]:
        """获取指定反应的生成物"""
        return self.reactions[reaction_idx]['products']
    
    def get_free_energy_barrier(self, reaction_idx: int) -> float:
        """获取指定反应的自由能垒"""
        return self.reactions[reaction_idx]['free_energy_barrier']
    
    def get_num_reactions(self) -> int:
        """获取反应数量"""
        return len(self.reactions)
    
    def get_all_species(self) -> List[str]:
        """获取所有化学物种"""
        return list(self.species)
    
    def get_initial_concentrations(self) -> Dict[str, float]:
        """获取初始浓度"""
        return self.initial_concentrations.copy()
    
    def validate_network(self) -> bool:
        """Validate the integrity of the reaction network"""
        # Check if there are reactions
        if len(self.reactions) == 0:
            print("Error: Reaction network is empty")
            return False
        
        # Check if there are species
        if len(self.species) == 0:
            print("Error: No chemical species detected")
            return False
        
        # Check if initial concentrations are set
        if len(self.initial_concentrations) == 0:
            print("Warning: Initial concentrations not set")
        
        return True
