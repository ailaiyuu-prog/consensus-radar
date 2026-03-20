# -*- coding: utf-8 -*-
"""
共识雷达系统配置文件
"""

# ============= Reddit API 配置 =============
# 在 https://www.reddit.com/prefs/apps 创建应用获取
REDDIT_CLIENT_ID = ""  # 填入你的 client_id
REDDIT_CLIENT_SECRET = ""  # 填入你的 client_secret
REDDIT_USER_AGENT = "ConsensusRadar:v1.0 (by /u/yourusername)"

# ============= 百度指数配置 =============
# 百度指数需要登录态 Cookie，如无法获取可留空（将使用模拟数据）
BAIDU_INDEX_COOKIE = ""

# ============= 默认关键词 =============
DEFAULT_KEYWORDS = [
    "artificial intelligence",
    "climate change",
    "blockchain technology",
    "renewable energy",
    "quantum computing",
    "electric vehicles",
    "digital currency",
    "space exploration"
]

# ============= 运行模式 =============
# demo: 使用模拟数据（无需 API 密钥）
# live: 使用真实 API（需要配置密钥）
RUN_MODE = "demo"

# ============= 输出配置 =============
OUTPUT_DIR = "./reports"  # 报告输出目录
