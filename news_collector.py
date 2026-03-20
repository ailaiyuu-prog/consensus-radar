# -*- coding: utf-8 -*-
"""
数据采集模块
支持 Google Trends、百度指数、Reddit 数据收集
"""

import requests
from datetime import datetime, timedelta
import random
import time

class NewsCollector:
    def __init__(self, reddit_client_id=None, reddit_client_secret=None, 
                 reddit_user_agent=None, mode="demo"):
        """
        初始化数据采集器
        
        Args:
            reddit_client_id: Reddit API client_id
            reddit_client_secret: Reddit API client_secret
            reddit_user_agent: Reddit user agent
            mode: 运行模式 ("demo" 或 "live")
        """
        self.mode = mode
        self.reddit_client_id = reddit_client_id
        self.reddit_client_secret = reddit_client_secret
        self.reddit_user_agent = reddit_user_agent
        
        # 仅在 live 模式下初始化 Reddit 客户端
        if mode == "live" and reddit_client_id and reddit_client_secret:
            try:
                import praw
                self.reddit_client = praw.Reddit(
                    client_id=reddit_client_id,
                    client_secret=reddit_client_secret,
                    user_agent=reddit_user_agent
                )
            except Exception as e:
                print(f"警告：Reddit 客户端初始化失败：{e}")
                self.reddit_client = None
        else:
            self.reddit_client = None
    
    def fetch_google_trends(self, keyword, timeframe="today 7-d"):
        """获取 Google Trends 搜索热度"""
        if self.mode == "demo":
            # 演示模式：返回模拟数据
            return {
                "keyword": keyword,
                "data": {"default": {"maxValueIndex": 0, "averages": [{"value": random.randint(20, 100)}]}},
                "simulated": True
            }
        
        # 真实模式：调用 Google Trends API
        url = f"https://trends.google.com/trends/api/explore?hl=en-US&tz=0&req=%7B%22comparisonItem%22:%5B%7B%22keyword%22:%22{keyword}%22,%22geo%22:%22%22,%22time%22:%22{timeframe}%22%7D%5D,%22category%22:0,%22property%22:%22%22%7D"
        try:
            response = requests.get(url)
            return {"keyword": keyword, "data": response.text}
        except Exception as e:
            print(f"Error fetching Google Trends for {keyword}: {e}")
            return None
            
    def fetch_baidu_index(self, keyword):
        """获取百度指数数据"""
        if self.mode == "demo":
            # 演示模式：返回模拟数据
            return {
                "keyword": keyword,
                "data": {"userIndexes": {"all": {"data": [{"value": random.randint(1000, 10000)} for _ in range(7)]}}},
                "simulated": True
            }
        
        # 真实模式：需要 Cookie 认证
        url = f"https://index.baidu.com/api/SearchApi/index?word={keyword}&area=0&days=7"
        headers = {
            "User-Agent": "Mozilla/5.0",
            "Cookie": f"BDSVRTM={self.baidu_index_cookie}" if hasattr(self, 'baidu_index_cookie') else ""
        }
        try:
            response = requests.get(url, headers=headers)
            return {"keyword": keyword, "data": response.json()}
        except Exception as e:
            print(f"Error fetching Baidu Index for {keyword}: {e}")
            return None
    
    def fetch_reddit_data(self, keyword, subreddit="all", limit=50):
        """获取 Reddit 相关帖子"""
        if self.mode == "demo":
            # 演示模式：返回模拟数据
            return self._generate_simulated_reddit_data(keyword, limit)
        
        # 真实模式：使用 Reddit API
        if not self.reddit_client:
            print("警告：Reddit 客户端未初始化，返回模拟数据")
            return self._generate_simulated_reddit_data(keyword, limit)
        
        posts = []
        try:
            submissions = self.reddit_client.subreddit(subreddit).search(keyword, limit=limit)
            
            for submission in submissions:
                sentiment = self._analyze_sentiment(submission.title + " " + submission.selftext)
                posts.append({
                    "title": submission.title,
                    "text": submission.selftext[:500],
                    "score": submission.score,
                    "created_utc": datetime.fromtimestamp(submission.created_utc),
                    "subreddit": submission.subreddit.display_name,
                    "url": submission.url,
                    "sentiment": sentiment
                })
                time.sleep(0.1)  # 防止 API 限制
                
            return {"keyword": keyword, "posts": posts}
        except Exception as e:
            print(f"Error fetching Reddit data for {keyword}: {e}")
            return self._generate_simulated_reddit_data(keyword, limit)
    
    def _generate_simulated_reddit_data(self, keyword, limit=50):
        """生成模拟 Reddit 数据（用于演示模式）"""
        # 预设的情绪化标题模板
        title_templates = [
            f"Why {keyword} is changing everything",
            f"The future of {keyword} looks bright",
            f"Concerns about {keyword} are growing",
            f"New breakthrough in {keyword} announced",
            f"{keyword} adoption is accelerating",
            f"Experts debate the impact of {keyword}",
            f"Is {keyword} overhyped? Let's discuss",
            f"{keyword} could revolutionize the industry",
            f"The dark side of {keyword} nobody talks about",
            f"How {keyword} will shape our future"
        ]
        
        # 预设的子reddit
        subreddits = ["technology", "science", "worldnews", "Futurology", "news"]
        
        posts = []
        for i in range(min(limit, 50)):
            title = title_templates[i % len(title_templates)].replace("{keyword}", keyword)
            sentiment = random.uniform(-0.8, 0.9)  # 情绪分数 -0.8 到 0.9
            
            posts.append({
                "title": title,
                "text": f"Discussion about {keyword} and its implications...",
                "score": random.randint(10, 5000),
                "created_utc": datetime.now() - timedelta(hours=random.randint(1, 168)),
                "subreddit": random.choice(subreddits),
                "url": f"https://reddit.com/r/{random.choice(subreddits)}/post_{i}",
                "sentiment": sentiment
            })
        
        return {"keyword": keyword, "posts": posts}
    
    def _analyze_sentiment(self, text):
        """简单情绪分析（备用）"""
        try:
            from textblob import TextBlob
            return TextBlob(text).sentiment.polarity
        except:
            return 0.0
    
    def collect_multi_source_data(self, keywords):
        """收集多源数据"""
        all_data = {}
        total = len(keywords)
        
        for idx, keyword in enumerate(keywords, 1):
            print(f"  正在采集 [{idx}/{total}]: {keyword}")
            
            google_data = self.fetch_google_trends(keyword)
            baidu_data = self.fetch_baidu_index(keyword)
            reddit_data = self.fetch_reddit_data(keyword)
            
            all_data[keyword] = {
                "google_trends": google_data,
                "baidu_index": baidu_data,
                "reddit": reddit_data,
                "timestamp": datetime.now()
            }
            
            # 添加小延时避免请求过快
            time.sleep(0.2)
        
        return all_data
