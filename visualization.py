import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from typing import List, Dict, Optional


class Visualizer:
    """
    结果可视化类
    """
    
    def __init__(self, concentration_history: pd.DataFrame):
        self.concentration_history = concentration_history
        self.time_points = concentration_history.index
        self.species = concentration_history.columns
        

        
        # 定义颜色方案
        self.colors = [
            '#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd',
            '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf'
        ]
    
    def plot_concentration_time_series(self, 
                                      species: Optional[List[str]] = None,
                                      title: str = 'Species Concentration vs Time',
                                      xlabel: str = 'Time',
                                      ylabel: str = 'Concentration (%)',
                                      save_path: Optional[str] = None):
        """
        Plot of species concentration over time
        
        Args:
            species: 要绘制的物种列表，如果为None则绘制所有物种
            title: 图表标题
            xlabel: x轴标签
            ylabel: y轴标签
            save_path: 保存路径，如果为None则显示图表
        """
        plt.figure(figsize=(12, 8))
        
        if species is None:
            species = self.species
        
        for i, spec in enumerate(species):
            if spec in self.concentration_history.columns:
                plt.plot(self.time_points, 
                         self.concentration_history[spec],
                         color=self.colors[i % len(self.colors)],
                         linewidth=2,
                         label=spec)
        
        plt.title(title, fontsize=16, fontweight='bold')
        plt.xlabel(xlabel, fontsize=14)
        plt.ylabel(ylabel, fontsize=14)
        plt.legend(fontsize=12)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            plt.close()
        else:
            plt.show()
    
    def plot_final_concentrations(self,
                                 title: str = 'Final Species Concentration Distribution',
                                 xlabel: str = 'Species',
                                 ylabel: str = 'Concentration (%)',
                                 save_path: Optional[str] = None):
        """
        Bar plot of final final concentration distribution
        
        Args:
            title: 图表标题
            xlabel: x轴标签
            ylabel: y轴标签
            save_path: 保存路径，如果为None则显示图表
        """
        final_concentrations = self.concentration_history.iloc[-1]
        
        plt.figure(figsize=(10, 6))
        
        bars = plt.bar(range(len(final_concentrations)),
                      final_concentrations.values,
                      color=self.colors[:len(final_concentrations)])
        
        plt.title(title, fontsize=16, fontweight='bold')
        plt.xlabel(xlabel, fontsize=14)
        plt.ylabel(ylabel, fontsize=14)
        plt.xticks(range(len(final_concentrations)), final_concentrations.index, rotation=45)
        
        # 在柱子上添加数值标签
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                    f'{height:.2f}%', ha='center', va='bottom', fontsize=10)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            plt.close()
        else:
            plt.show()
    
    def plot_concentration_heatmap(self,
                                  title: str = 'Species Concentration Heatmap',
                                  xlabel: str = 'Time',
                                  ylabel: str = 'Species',
                                  save_path: Optional[str] = None):
        """
        Heatmap of species concentration
        
        Args:
            title: 图表标题
            xlabel: x轴标签
            ylabel: y轴标签
            save_path: 保存路径，如果为None则显示图表
        """
        plt.figure(figsize=(14, 8))
        
        # 转置数据以便物种在y轴，时间在x轴
        heatmap_data = self.concentration_history.T
        
        # 绘制热图
        im = plt.imshow(heatmap_data.values, cmap='YlOrRd', aspect='auto')
        
        # 设置坐标轴标签
        plt.title(title, fontsize=16, fontweight='bold')
        plt.xlabel(xlabel, fontsize=14)
        plt.ylabel(ylabel, fontsize=14)
        
        # 设置y轴刻度
        plt.yticks(range(len(heatmap_data.index)), heatmap_data.index)
        
        # 设置x轴刻度，只显示部分时间点
        step = max(1, len(self.time_points) // 10)
        plt.xticks(range(0, len(self.time_points), step), 
                  [f'{t:.2e}' for t in self.time_points[::step]],
                  rotation=45)
        
        # 添加颜色条
        cbar = plt.colorbar(im)
        cbar.set_label('Concentration (%)', fontsize=12)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            plt.close()
        else:
            plt.show()
    
    def generate_all_plots(self, save_dir: str = './'):
        """
        生成所有类型的图表
        
        Args:
            save_dir: 保存目录
        """
        # 时间序列图
        self.plot_concentration_time_series(
            save_path=f'{save_dir}/concentration_time_series.png'
        )
        
        # 最终浓度柱状图
        self.plot_final_concentrations(
            save_path=f'{save_dir}/final_concentrations.png'
        )
        
        # 浓度热图
        self.plot_concentration_heatmap(
            save_path=f'{save_dir}/concentration_heatmap.png'
        )
