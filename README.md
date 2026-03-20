# 📡 共识雷达系统 (Consensus Radar)

**版本**: v1.0  
**创建时间**: 2026-03-20  
**项目位置**: `/home/new/.openclaw/workspace/consensus-radar/`

---

## 📋 项目简介

共识雷达系统是一个**多源数据采集与情绪分析平台**，通过采集全球主流社交平台和数据平台的公开信息，分析特定主题/关键词的**共识强度 (CI Score)**，帮助识别正在形成的全球性共识趋势。

### 核心功能

| 功能模块 | 描述 |
|----------|------|
| 🔍 多源采集 | Google Trends + 百度指数 + Reddit 三平台数据 |
| 📊 情绪分析 | NLP 情绪极性分析 + 地理覆盖度计算 |
| 📈 共识评分 | CI Score 综合评分算法 (0-10 分) |
| 📝 报告生成 | 自动识别高潜力主题、风险警示 |

---

## 🏗️ 系统架构

```
┌─────────────────────────────────────────────────────────┐
│                    共识雷达系统                          │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ news_collector│  │sentiment_    │  │ report_      │  │
│  │ .py          │  │ analyzer.py  │  │ generator.py │  │
│  │              │  │              │  │              │  │
│  │ • Google     │  │ • 情绪分析    │  │ • 排序展示   │  │
│  │ • Baidu      │  │ • 地理识别    │  │ • 高潜力识别 │  │
│  │ • Reddit     │  │ • CI 计算     │  │ • 风险警示   │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│                        ↓                                │
│              ┌──────────────────┐                       │
│              │    main.py       │                       │
│              │   (主程序入口)    │                       │
│              └──────────────────┘                       │
└─────────────────────────────────────────────────────────┘
```

---

## 📁 文件结构

```
consensus-radar/
├── main.py                # 主程序入口，协调各模块
├── news_collector.py      # 数据采集模块
├── sentiment_analyzer.py  # 情绪分析与 CI 评分模块
├── report_generator.py    # 报告生成模块
├── requirements.txt       # Python 依赖包
└── README.md              # 项目说明书 (本文件)
```

---

## 🔧 依赖安装

### 环境要求
- Python 3.8+
- pip 包管理器

### 安装命令

```bash
cd consensus-radar
pip install -r requirements.txt
```

### 依赖包说明

| 包名 | 版本要求 | 用途 |
|------|----------|------|
| `requests` | >=2.28.0 | HTTP 请求 (Google Trends/Baidu API) |
| `praw` | >=7.7.0 | Reddit API 客户端 |
| `textblob` | >=0.17.1 | NLP 情绪分析 |
| `pandas` | >=1.5.0 | 数据处理 |
| `numpy` | >=1.23.0 | 数值计算 |

---

## ⚙️ 配置说明

### 1. Reddit API 配置

需要在 [Reddit Apps](https://www.reddit.com/prefs/apps) 创建应用：

```python
REDDIT_CLIENT_ID = "your_client_id"
REDDIT_CLIENT_SECRET = "your_client_secret"
REDDIT_USER_AGENT = "ConsensusRadar:v1.0 (by /u/yourusername)"
```

### 2. 百度指数配置

百度指数需要登录态 Cookie，建议：
- 使用第三方数据服务替代
- 或手动获取 Cookie 后填入 `baidu_index_api_key`

### 3. 关键词配置

默认监控关键词（可在 `main.py` 中修改）：

```python
default_keywords = [
    "artificial intelligence",
    "climate change",
    "blockchain technology",
    "renewable energy",
    "quantum computing",
    "electric vehicles",
    "digital currency",
    "space exploration"
]
```

---

## 🚀 使用方法

### 快速启动

```bash
python main.py
```

### 交互流程

1. 程序启动后提示输入关键词
2. 可直接回车使用默认关键词，或输入自定义关键词（逗号分隔）
3. 系统自动执行三步流程：
   - [1/3] 采集多源数据
   - [2/3] 情绪分析与共识计算
   - [3/3] 生成共识报告
4. 报告保存为 `consensus_radar_report_YYYYMMDD_HHMMSS.txt`

### 示例输出

```bash
# 使用默认关键词
python3 main.py

# 使用自定义关键词
python3 main.py "artificial intelligence, blockchain, renewable energy"
```

**运行输出示例**:
```
=== Consensus Radar System ===
运行模式：演示模式 (模拟数据)
开始时间：2026-03-20 09:28:29

开始采集以下关键词的数据：artificial intelligence, blockchain, renewable energy

[1/3] 正在采集多源数据...
  正在采集 [1/3]: artificial intelligence
  正在采集 [2/3]: blockchain
  正在采集 [3/3]: renewable energy
✓ 数据采集完成

[2/3] 正在分析情绪并计算共识强度...
✓ 情绪分析与共识计算完成

[3/3] 正在生成共识报告...
✓ 报告生成完成

============================================================
共识雷达报告已生成！
报告文件：./reports/consensus_radar_report_20260320_092830.txt
============================================================
```

---

## 📊 CI Score 评分算法

### 计算公式

```
CI Score = (
    0.25 × Google 趋势分 +
    0.25 × 百度指数分 +
    0.30 × 情绪强度分 +
    0.20 × 地理覆盖分
)
```

### 评分维度

| 维度 | 权重 | 计算方式 |
|------|------|----------|
| Google 趋势 | 25% | 搜索热度归一化 (0-10) |
| 百度指数 | 25% | 搜索指数归一化 (0-10) |
| 情绪强度 | 30% | |avg_sentiment| × 10 |
| 地理覆盖 | 20% | 覆盖区域数 / 总区域数 × 10 |

### 分数解读

| CI Score | 共识强度 | 含义 |
|----------|----------|------|
| 0-3 | 低 | 话题热度低，未形成共识 |
| 3-6.5 | 中 | 有一定讨论，共识在形成中 |
| 6.5-10 | 高 | 强共识，高潜力主题 ⭐ |

---

## 📝 报告内容

生成的报告包含以下章节：

### 1. TOP CONSENSUS THEMES
按 CI 分数降序排列的主题列表，包含：
- CI Score
- 平均情绪 (正向/负向)
- 地理覆盖范围
- 总提及数
- 情绪一致性百分比

### 2. HIGH-POTENTIAL EMERGING CONSENSUS
CI Score > 6.5 的高潜力主题标识

### 3. MOST GLOBALLY COVERED THEMES
地理覆盖最广的前 3 个主题

### 4. POLARIZED TOPICS WARNING
情绪极化风险警示（高情绪强度 + 低一致性）

---

## 🔌 扩展建议

### 可接入的数据源

| 数据源 | 类型 | 优先级 |
|--------|------|--------|
| Twitter API v2 | 社交媒体 | ⭐⭐⭐ |
| 微博 API | 社交媒体 | ⭐⭐⭐ |
| 腾讯财经 API | 财经新闻 | ⭐⭐ |
| OpenNews API | 加密货币新闻 | ⭐⭐ |
| 知乎 API | 问答社区 | ⭐⭐ |
| Telegram 频道 | 即时通讯 | ⭐ |

### 可增强的功能

1. **实时数据流**: WebSocket 接入实时推文/新闻流
2. **可视化仪表盘**: Web 界面展示趋势图表
3. **历史对比**: 存储历史数据，支持时间序列分析
4. **告警系统**: CI Score 突变时发送通知
5. **多语言支持**: 中文/英文情绪分析切换

---

## ⚠️ 注意事项

1. **API 限制**: Reddit/Google Trends 有请求频率限制，建议添加延时
2. **认证安全**: 不要将 API 密钥提交到版本控制
3. **数据准确性**: 百度指数需要有效 Cookie，否则返回 0
4. **网络环境**: 部分 API 可能需要代理访问

---

## 📄 许可证

本项目为学习/研究用途，请遵守各平台 API 使用条款。

---

## 📞 技术支持

如有问题或建议，欢迎反馈！

---

*最后更新：2026-03-20*
