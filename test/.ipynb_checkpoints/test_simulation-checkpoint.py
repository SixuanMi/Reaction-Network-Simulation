import os
import shutil
import subprocess
import pandas as pd


def test_simulation():
    """
    测试化学反应动力学模拟
    """
    print("开始测试化学反应动力学模拟器...")
    
    # 测试文件路径
    reactions_file = "example_reactions.csv"
    initial_file = "example_initial.csv"
    output_dir = "test_results"
    
    # 清除之前的测试结果
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    
    try:
        # 1. 检查输入文件是否存在
        print("\n1. 检查输入文件...")
        if not os.path.exists(reactions_file):
            raise FileNotFoundError(f"反应网络文件不存在: {reactions_file}")
        if not os.path.exists(initial_file):
            raise FileNotFoundError(f"初始浓度文件不存在: {initial_file}")
        print("✓ 输入文件检查通过")
        
        # 2. 运行模拟
        print("\n2. 运行模拟...")
        command = [
            "python", "../main.py",
            "--reactions", reactions_file,
            "--initial", initial_file,
            "--temperature", "298.15",
            "--steps", "50000",
            "--time-step", "1", 
            "--phase", "gas",
            "--output-dir", output_dir
        ]
        
        result = subprocess.run(command, capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"模拟执行失败: {result.stderr}")
            return False
        
        print("✓ 模拟执行成功")
        
        # 3. 检查输出文件
        print("\n3. 检查输出文件...")
        expected_files = [
            "final_concentrations.csv",
            "concentration_history.csv",
            "concentration_time_series.png",
            "final_concentrations.png",
            "concentration_heatmap.png"
        ]
        
        for file in expected_files:
            file_path = os.path.join(output_dir, file)
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"输出文件不存在: {file_path}")
        
        print("✓ 所有输出文件生成成功")
        
        # 4. 验证输出数据
        print("\n4. 验证输出数据...")
        
        # 读取最终浓度文件
        final_concentrations = pd.read_csv(os.path.join(output_dir, "final_concentrations.csv"))
        
        # 检查浓度总和是否为100%
        total_concentration = final_concentrations["initial_concentration"].sum()
        if not abs(total_concentration - 100.0) < 1e-6:
            raise ValueError(f"最终浓度总和应为100%，实际为: {total_concentration:.6f}%")
        
        # 读取浓度历史文件
        concentration_history = pd.read_csv(os.path.join(output_dir, "concentration_history.csv"))
        
        # 检查历史记录长度是否正确
        if len(concentration_history) != 50001:  # steps + 1 (初始状态)
            raise ValueError(f"浓度历史记录长度应为50001，实际为: {len(concentration_history)}")
        
        print("✓ 输出数据验证通过")
        
        # 5. 显示模拟结果摘要
        print("\n5. 模拟结果摘要:")
        print("最终物种浓度:")
        for _, row in final_concentrations.iterrows():
            print(f"  {row['species_name']}: {row['initial_concentration']:.4f}%")
            
        print(f"\n✓ 所有测试通过！")
        print(f"测试结果保存在: {os.path.abspath(output_dir)}")
        
        return True
    
    except Exception as e:
        print(f"\n✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    test_simulation()
