# 🤖 CNN MNIST 手写数字识别

使用卷积神经网络实现手写数字 0-9 的自动识别，展示完整的机器学习工作流程。

## ✨ 功能特性

- **模型训练**：使用 CNN 架构训练 MNIST 分类模型
- **性能评估**：计算测试集准确率与损失值
- **预测可视化**：随机抽样展示预测结果与真实标签对比
- **训练监控**：早停机制、最佳模型保存、验证集监控
- **灵活配置**：支持命令行参数调整训练超参数

## 🛠️ 技术栈

- **深度学习框架**：TensorFlow 2.12+ / Keras
- **数据处理**：NumPy, Matplotlib
- **模型架构**：卷积层 + 池化层 + 全连接层 + Dropout
- **优化技术**：Adam 优化器、早停、模型检查点

## 📋 环境要求

- **Python**: 3.9+ (推荐 3.10+)
- **TensorFlow**: 2.12+ (支持 CPU/GPU)
- **其他依赖**: 见 `requirements.txt`

## 🚀 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 训练模型
```bash
# 基础训练（5轮，批次大小128）
python train_and_eval.py --epochs 5 --batch-size 128

# 快速验证（2轮训练）
python train_and_eval.py --epochs 2 --batch-size 64
```

### 3. 评估已有模型
```bash
# 仅评估，不训练
python train_and_eval.py --evaluate --model-path models/cnn_mnist.keras
```

### 4. 预测可视化
```bash
# 随机抽样16个样本进行预测展示
python train_and_eval.py --predict --num-samples 16 --model-path models/cnn_mnist.keras
```

## ⚙️ 参数说明

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--epochs` | 5 | 训练轮数 |
| `--batch-size` | 128 | 批次大小 |
| `--model-path` | `models/cnn_mnist.keras` | 模型保存/加载路径 |
| `--evaluate` | False | 仅评估模式（不训练） |
| `--predict` | False | 预测可视化模式 |
| `--num-samples` | 16 | 可视化样本数量 |

## 📁 项目结构

```
cnn-mnist/
├── train_and_eval.py      # 主程序：训练/评估/预测
├── requirements.txt       # Python 依赖包
├── README.md             # 项目说明
├── models/               # 训练输出目录
│   └── cnn_mnist.keras   # 保存的模型文件
└── artifacts/            # 可视化结果目录
    └── pred_samples.png  # 预测结果图像
```

## 🎯 模型架构

```
输入层: (28, 28, 1) 灰度图像
├── Conv2D(32, 3x3) + ReLU + MaxPool(2x2)
├── Conv2D(64, 3x3) + ReLU + MaxPool(2x2)
├── Dropout(0.25)
├── Flatten
├── Dense(128) + ReLU + Dropout(0.5)
└── Dense(10) + Softmax  # 输出层：10个数字类别
```

## 📊 预期性能

- **训练时间**: 约 2-5 分钟（CPU）/ 30秒-1分钟（GPU）
- **测试准确率**: 通常 > 99%
- **模型大小**: 约 1.2MB

## 🔧 故障排除

### TensorFlow 安装问题
```bash
# 如果安装失败，尝试 CPU 版本
pip install tensorflow-cpu==2.13.*

# 或降级到稳定版本
pip install tensorflow==2.12.*
```

### 内存不足
- 减小 `--batch-size` 参数（如改为 32 或 64）
- 关闭其他占用内存的程序

### 可视化问题
- 程序会自动保存图像到 `artifacts/pred_samples.png`
- 在无图形界面环境也能正常运行

## 📚 学习资源

- [MNIST 数据集介绍](http://yann.lecun.com/exdb/mnist/)
- [TensorFlow 官方教程](https://www.tensorflow.org/tutorials)
- [Keras 文档](https://keras.io/)

## 🎓 教学价值

本项目适合：
- 机器学习入门学习
- 深度学习实践练习
- 计算机视觉基础理解
- 模型训练流程掌握


