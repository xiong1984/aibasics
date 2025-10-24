# AI Personal Writing Assistant

一个智能的AI个人写作风格技能，能够学习您的个人写作风格，并为不同社交媒体平台生成符合平台特性且保持个人风格的内容。

## 功能特点

- 🎯 **风格学习**: 通过分析您的写作样本建立个性化风格模型
- 🔄 **多平台适配**: 自动为微博、朋友圈、LinkedIn、Twitter等平台调整内容格式
- ⚡ **实时生成**: 秒级内容生成，支持实时预览和编辑
- 📊 **质量保证**: 自动语法检查、风格一致性验证和平台合规性检查
- 🛡️ **隐私保护**: 本地数据存储，保护您的写作隐私

## 系统要求

- Python 3.11+
- 4GB RAM (推荐8GB)
- 2GB磁盘空间

## 快速开始

### 1. 安装依赖

```bash
# 克隆仓库
git clone https://github.com/your-org/ai-personal-writing-assistant.git
cd ai-personal-writing-assistant

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 启动应用

```bash
# 启动Streamlit界面
streamlit run src/ui/streamlit_app.py
```

### 3. 创建风格档案

1. 在浏览器中打开应用 (通常在 http://localhost:8501)
2. 注册新账户
3. 上传5-10个写作样本
4. 训练您的个人风格模型
5. 开始生成内容！

## 项目结构

```
src/
├── core/                    # 核心AI功能
│   ├── style_analyzer.py    # 风格分析器
│   ├── content_generator.py # 内容生成器
│   ├── platform_adapter.py  # 平台适配器
│   └── quality_validator.py # 质量验证器
├── models/                  # 数据模型
├── services/                # 业务服务
├── api/                     # API接口
├── ui/                      # 用户界面
├── data/                    # 数据文件
├── utils/                   # 工具函数
└── config/                  # 配置文件
```

## 开发

### 设置开发环境

```bash
# 安装开发依赖
pip install -r requirements-dev.txt

# 安装pre-commit hooks
pre-commit install

# 运行测试
pytest

# 代码格式化
black src/ tests/
isort src/ tests/
```

### API文档

启动FastAPI服务器查看API文档：

```bash
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

访问 http://localhost:8000/docs 查看交互式API文档。

## 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 贡献

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详细信息。

## 支持

- 📖 [完整文档](https://docs.aiwriting-assistant.com)
- 🐛 [问题反馈](https://github.com/your-org/ai-personal-writing-assistant/issues)
- 💬 [社区讨论](https://github.com/your-org/ai-personal-writing-assistant/discussions)