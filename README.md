# AI Basics - 机器学习与深度学习代码学习经典案例

本项目提供了一套完整的机器学习与深度学习代码学习案例，适合初学者系统地学习AI技术。项目内容从基础知识开始，逐步深入到高级的语言模型训练。

## 📁 项目结构

```
aibasics/
├── 0初级基础知识机器学习/          # 机器学习基础概念和算法
│   ├── bankcreditcard.ipynb        # 银行信用卡分析
│   ├── boston.ipynb               # 波士顿房价预测
│   ├── cpu-utilization-over-time.ipynb  # CPU利用率分析
│   ├── decision-tree.ipynb        # 决策树算法
│   ├── gradient-colab.ipynb       # 梯度下降算法
│   ├── k-means.ipynb             # K-means聚类算法
│   ├── multifactor.ipynb         # 多因子分析
│   └── nlpanalysis.ipynb         # 自然语言处理分析
├── 1训练模型基础知识/              # 深度学习模型基础
│   ├── collaborative-filtering.ipynb     # 协同过滤推荐系统
│   ├── deeplearning-cnn.ipynb     # 卷积神经网络(CNN)
│   ├── deeplearning-digits.ipynb  # 手写数字识别
│   └── gradient-boosting-trees-customer.ipynb  # 梯度提升树客户分析
├── 2训练模型练习/                 # 实际项目练习
│   ├── hg_2影评-colab.ipynb      # 影评情感分析
│   └── plantdiseases.ipynb       # 植物疾病识别
└── 3语言模型训练/                 # 高级语言模型训练
    ├── Llama3_1_(8B)_GRPO-colab.ipynb     # Llama3.1模型训练
    ├── hg_faq1-colab.ipynb       # 问答系统训练
    └── 电影知识问答专家-colab.ipynb        # 电影领域问答专家
```

## 🎯 学习路径

### 阶段1：机器学习基础
- **适合人群**：AI初学者，有一定编程基础
- **学习内容**：
  - 基础算法：决策树、K-means聚类
  - 数据分析：银行数据、房价预测
  - 自然语言处理入门

### 阶段2：深度学习入门
- **适合人群**：完成阶段1的学习者
- **学习内容**：
  - 神经网络基础
  - 卷积神经网络(CNN)
  - 推荐系统算法
  - 梯度提升算法

### 阶段3：实战项目
- **适合人群**：掌握基础理论的学习者
- **学习内容**：
  - 情感分析项目
  - 图像识别项目
  - 完整的机器学习流水线

### 阶段4：语言模型高级训练
- **适合人群**：有深度学习基础的学习者
- **学习内容**：
  - 大型语言模型训练
  - 领域特定模型微调
  - 问答系统构建

## 📋 环境要求

### 基础环境
- Python 3.8+
- Jupyter Notebook
- Google Colab（推荐，部分notebook支持）

### 主要依赖库
- numpy, pandas
- scikit-learn
- tensorflow/keras
- pytorch
- transformers（语言模型部分）

## 🚀 快速开始

1. **克隆仓库**
   ```bash
   git clone https://github.com/xiong1984/aibasics.git
   cd aibasics
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **选择学习阶段**
   - 初学者：从 `0初级基础知识机器学习/` 开始
   - 有基础者：直接跳转到相应阶段

4. **运行Notebook**
   ```bash
   jupyter notebook
   ```
   或使用Google Colab在线运行

## 📚 学习建议

1. **循序渐进**：按照目录顺序学习，不要跳跃
2. **动手实践**：每个notebook都要亲自运行代码，修改参数
3. **理解原理**：不仅要运行代码，更要理解背后的数学原理
4. **项目实战**：完成基础学习后，尝试独立完成项目练习
5. **持续更新**：AI技术发展迅速，持续学习最新技术

## 💡 使用提示

- 部分notebook标记为`colab`，建议在Google Colab中运行以获得GPU支持
- 数据文件通常包含在notebook中或提供下载链接
- 遇到问题时，可以先查看notebook中的注释和说明

## 🤝 贡献指南

欢迎提交Issue和Pull Request来改进这个学习资源：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开Pull Request

## 📄 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## ⭐ 致谢

如果这个项目对您的学习有帮助，请给个Star⭐来支持我们的工作！

---

**让我们一起在AI的学习道路上前进！** 🤖✨