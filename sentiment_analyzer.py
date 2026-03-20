
import numpy as np
from collections import Counter
import re

class SentimentAnalyzer:
    def __init__(self):
        self.region_keywords = {
            'US': ['america', 'united states', 'usa', 'washington', 'new york'],
            'EU': ['europe', 'eu', 'germany', 'france', 'uk', 'london', 'berlin', 'paris'],
            'CN': ['china', 'chinese', 'beijing', 'shanghai', 'hk', 'hong kong']
        }
    
    def analyze_text_sentiment(self, texts):
        """分析文本情绪极性"""
        from textblob import TextBlob
        sentiments = []
        for text in texts:
            blob = TextBlob(text)
            sentiments.append(blob.sentiment.polarity)
        return sentiments
    
    def extract_regions_from_texts(self, texts):
        """从文本中提取提及的地区"""
        regions_mentioned = set()
        for text in texts:
            text_lower = text.lower()
            for region, keywords in self.region_keywords.items():
                if any(kw in text_lower for kw in keywords):
                    regions_mentioned.add(region)
        return list(regions_mentioned)
    
    def calculate_consensus_score(self, keyword_data):
        """计算共识强度分数(CI Score)"""
        scores = {}
        
        for keyword, data in keyword_data.items():
            # 获取Google Trends热度（简化处理）
            trend_score = len(str(data['google_trends'])) if data['google_trends'] else 0
            
            # 获取百度指数数据
            baidu_score = 0
            if data['baidu_index'] and 'data' in data['baidu_index']:
                try:
                    baidu_data = data['baidu_index']['data']
                    if 'userIndexes' in baidu_data:
                        index_list = baidu_data['userIndexes']['all']['data'] if baidu_data['userIndexes'] else []
                        baidu_score = sum([int(point['value']) for point in index_list]) if index_list else 0
                except:
                    baidu_score = 0
            
            # 获取Reddit情绪数据
            reddit_sentiments = []
            reddit_texts = []
            geographic_coverage = []
            
            if data['reddit'] and data['reddit']['posts']:
                posts = data['reddit']['posts']
                reddit_sentiments = [post['sentiment'] for post in posts]
                reddit_texts = [post['title'] + " " + post['text'] for post in posts]
                geographic_coverage = self.extract_regions_from_texts(reddit_texts)
                
                avg_sentiment = np.mean(reddit_sentiments) if reddit_sentiments else 0
                
                # 计算情绪一致性（标准差倒数）
                sentiment_std = np.std(reddit_sentiments) if len(reddit_sentiments) > 1 else 1
                consistency_score = 1 / (1 + sentiment_std)
                
                # 计算地理广度
                geographic_score = len(geographic_coverage) / len(self.region_keywords)
                
                # 综合评分公式 (调整权重分配)
                ci_score = (
                    0.25 * min(trend_score / 1000, 10) +  # Google趋势权重
                    0.25 * min(baidu_score / 10000, 10) +  # 百度指数权重
                    0.3 * abs(avg_sentiment) * 10 +  # 情绪强度权重
                    0.2 * geographic_score * 10  # 地理覆盖面权重
                )
                
                scores[keyword] = {
                    "ci_score": round(ci_score, 2),
                    "avg_sentiment": round(avg_sentiment, 3),
                    "geographic_coverage": geographic_coverage,
                    "total_mentions": len(posts),
                    "consistency": round(consistency_score, 3),
                    "sources": {
                        "google_trends": trend_score,
                        "baidu_index": baidu_score,
                        "reddit_posts": len(posts)
                    }
                }
            else:
                scores[keyword] = {
                    "ci_score": 0,
                    "avg_sentiment": 0,
                    "geographic_coverage": [],
                    "total_mentions": 0,
                    "consistency": 0,
                    "sources": {
                        "google_trends": trend_score,
                        "baidu_index": baidu_score,
                        "reddit_posts": 0
                    }
                }
                
        return scores
