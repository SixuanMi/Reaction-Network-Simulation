# 化学反应动力学模拟器

这是一个基于Python的化学反应动力学模拟器，用于模拟化学反应网络的动态演化过程，预测不同条件下各化学物种的分布变化。

## 功能特点

- **灵活的反应网络定义**：支持单分子和双分子反应，可逆反应
- **多种反应速率计算模型**：支持气相和液相反应，考虑了温度、自由能垒等因素
- **完整的动力学模拟**：支持多步模拟，追踪各物种浓度变化
- **丰富的结果输出**：输出最终浓度和完整的浓度轨迹数据
- **专业的可视化**：生成时间序列图、最终浓度柱状图和浓度热图

## 安装依赖

```bash
pip install pandas numpy matplotlib
```

## 使用方法

### 基本用法

```bash
python main.py \
    --reactions <反应网络CSV文件> \
    --initial <初始浓度CSV文件> \
    --temperature <温度(K)> \
    --steps <模拟步数> \
    --phase <反应相态(gas/liquid)> \
    --output-dir <输出目录>
```

### 参数说明

- `--reactions`: 反应网络CSV文件路径（必需）
- `--initial`: 初始浓度CSV文件路径（必需）
- `--temperature`: 反应温度，单位：K（必需）
- `--steps`: 模拟步数（必需）
- `--phase`: 反应相态，可选值：'gas' 或 'liquid'（必需）
- `--time-step`: 时间步长，默认值：1e-6
- `--output-dir`: 输出目录，默认值：'./results'

### 示例

```bash
python main.py \
    --reactions example_reactions.csv \
    --initial example_initial.csv \
    --temperature 300 \
    --steps 10000 \
    --phase gas \
    --output-dir example_results
```

## 输入文件格式

### 反应网络CSV文件

格式：
```csv
节点a名称,节点b名称,节点c名称,节点d名称,节点a+b->节点c+d的自由能垒
```

说明：
- `节点a名称`: 第一个反应物名称（不能为空）
- `节点b名称`: 第二个反应物名称（可为空，表示单分子反应）
- `节点c名称`: 第一个生成物名称（不能为空）
- `节点d名称`: 第二个生成物名称（可为空，表示单分子反应）
- `节点a+b->节点c+d的自由能垒`: 反应的自由能垒，单位：kJ/mol

示例：
```csv
节点a名称,节点b名称,节点c名称,节点d名称,节点a+b->节点c+d的自由能垒
A,,B,,20.5
B,,C,,15.2
A,B,,C,25.3
```

### 初始浓度CSV文件

格式：
```csv
节点名称,起始条件时初始数量
```

说明：
- `节点名称`: 化学物种名称
- `起始条件时初始数量`: 初始浓度，单位：%（总和应为100%）

示例：
```csv
节点名称,起始条件时初始数量
A,100.0
```

## 输出文件

### 最终浓度文件 (final_concentrations.csv)

格式与初始浓度文件相同，包含模拟结束后各物种的浓度。

### 浓度历史文件 (concentration_history.csv)

包含每一步模拟后各物种的浓度，可用于后续分析和可视化。

### 可视化图表

- `concentration_time_series.png`: 物种浓度随时间变化的曲线图
- `final_concentrations.png`: 最终物种浓度分布的柱状图
- `concentration_heatmap.png`: 物种浓度热图

## 扩展与自定义

### 添加新的反应速率计算模型

1. 创建一个新的类，继承自`ReactionRateCalculator`
2. 实现`calculate_forward_rate`和`calculate_backward_rate`方法
3. 在`create_rate_calculator`函数中添加新的模型选项

### 调整模拟参数

可以通过调整以下参数来优化模拟结果：
- `--time-step`: 时间步长，根据反应速率调整
- `--steps`: 模拟步数，根据所需的模拟时间调整

## 注意事项

1. 确保反应网络的完整性和一致性
2. 初始浓度总和应为100%，否则程序会自动归一化
3. 时间步长的选择应根据反应速率进行调整，过小会增加计算时间，过大可能导致数值不稳定
4. 反应速率计算模型中的参数（如指前因子）可能需要根据具体反应系统进行调整

## 示例结果

运行示例命令后，将在`example_results`目录中生成以下文件：
- `final_concentrations.csv`: 最终浓度数据
- `concentration_history.csv`: 浓度历史数据
- `concentration_time_series.png`: 时间序列图
- `final_concentrations.png`: 最终浓度柱状图
- `concentration_heatmap.png`: 浓度热图

## 许可证

MIT
