# Felix Yang 求职作品集

本仓库展示全栈开发、机器学习与算法实现能力，包含三个核心项目：

## 📁 项目概览

### 1. 🤖 CNN 手写数字识别 (`cnn-mnist/`)
- **技术栈**：Python, TensorFlow/Keras, NumPy, Matplotlib
- **功能**：使用卷积神经网络训练 MNIST 分类模型，支持训练、评估、预测可视化
- **亮点**：完整的 ML 工作流，包含数据预处理、模型设计、训练监控、结果可视化
- **适用场景**：机器学习入门、计算机视觉基础、深度学习实践

### 2. 🌐 个人博客 (`blog-portfolio/`)
- **技术栈**：HTML5, CSS3, JavaScript (ES6+)
- **设计风格**：苹果极简风格，注重细节与用户体验
- **功能**：响应式设计、自动年级更新、项目展示、联系方式
- **亮点**：现代化 UI/UX 设计，代码简洁优雅，易于维护扩展

### 3. 📚 算法专题 (`algorithm/`)
- **技术栈**：Python 3.9+, C11
- **覆盖范围**：基础算法、搜索、排序、图论、字符串、数据结构
- **特色**：零基础友好，每行代码详细注释，Python/C 双语言对比
- **教学价值**：适合算法学习、面试准备、性能优化研究

## 🚀 快速开始

### 环境要求
- **Python**: 3.9+ (推荐 3.10+)
- **Node.js**: 16+ (仅博客项目需要，用于本地开发)
- **C 编译器**: GCC 或 Clang (仅算法 C 版本需要)

### 运行指南

#### CNN 项目
```bash
cd cnn-mnist
pip install -r requirements.txt
python train_and_eval.py --epochs 5 --predict
```

#### 个人博客
```bash
cd blog-portfolio
# 直接用浏览器打开 index.html
# 或使用本地服务器：
python -m http.server 8000
# 然后访问 http://localhost:8000
```

#### 算法专题
```bash
cd algorithm/basics
python dfs_bfs.py

# C 版本编译运行
cd ../c
gcc -O2 -std=c11 -o union_find union_find.c
./union_find
```

## 📋 项目结构

```
Samples/
├── cnn-mnist/           # 机器学习项目
│   ├── train_and_eval.py
│   ├── requirements.txt
│   ├── models/          # 训练输出
│   └── artifacts/       # 可视化结果
├── blog-portfolio/      # 前端项目
│   ├── index.html
│   ├── styles.css
│   └── main.js
└── algorithm/           # 算法专题
    ├── basics/          # 基础算法
    ├── search/          # 搜索算法
    ├── sorting/         # 排序算法
    ├── graph/           # 图论算法
    ├── strings/         # 字符串算法
    ├── data_structures/ # 数据结构
    └── c/              # C 语言版本
```

## 🎯 技术亮点

- **跨语言实现**：Python 教学版 + C 性能版，展示不同语言特性
- **完整工程实践**：从数据预处理到模型部署的完整 ML 流程
- **现代化前端**：响应式设计、优雅动画、用户体验优化
- **算法教学**：零基础友好，详细注释，复杂度分析
- **代码质量**：类型注解、错误处理、文档完善

## 📞 联系方式

- **邮箱**: yangzihao_666@163.com
- **QQ**: 3358672245

---

*本项目集持续更新中，欢迎交流学习！*


