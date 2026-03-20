#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
共识雷达系统主程序
功能：采集多源数据 -> 情绪分析 -> 生成共识报告
"""

import sys
import os
from datetime import datetime

# 导入配置
from config import (
    REDDIT_CLIENT_ID,
    REDDIT_CLIENT_SECRET,
    REDDIT_USER_AGENT,
    DEFAULT_KEYWORDS,
    RUN_MODE,
    OUTPUT_DIR
)

from news_collector import NewsCollector
from sentiment_analyzer import SentimentAnalyzer
from report_generator import generate_consensus_report_bilingual, save_report_to_file

def main(keywords=None):
    """
    主函数
    
    Args:
        keywords: 关键词列表，如为 None 则使用默认关键词
    """
    # 确保输出目录存在
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # 使用传入的关键词或默认关键词
    if keywords is None:
        keywords = DEFAULT_KEYWORDS
    
    print("=== Consensus Radar System ===")
    print(f"运行模式：{'演示模式 (模拟数据)' if RUN_MODE == 'demo' else '实时模式 (真实 API)'}")
    print(f"开始时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"\n开始采集以下关键词的数据：{', '.join(keywords)}")
    
    # 初始化组件
    collector = NewsCollector(
        REDDIT_CLIENT_ID, 
        REDDIT_CLIENT_SECRET, 
        REDDIT_USER_AGENT,
        mode=RUN_MODE
    )
    analyzer = SentimentAnalyzer()
    
    # 第一步：采集多源数据
    print("\n[1/3] 正在采集多源数据...")
    raw_data = collector.collect_multi_source_data(keywords)
    print("✓ 数据采集完成")
    
    # 第二步：分析情绪并计算共识分数
    print("\n[2/3] 正在分析情绪并计算共识强度...")
    consensus_scores = analyzer.calculate_consensus_score(raw_data)
    print("✓ 情绪分析与共识计算完成")
    
    # 第三步：生成报告
    print("\n[3/3] 正在生成共识报告...")
    full_report, cn_report, en_report = generate_consensus_report_bilingual(consensus_scores)
    filepaths = save_report_to_file((full_report, cn_report, en_report), output_dir=OUTPUT_DIR, save_separate=True)
    print("✓ 报告生成完成")
    
    # 输出结果
    print(f"\n{'='*60}")
    print("共识雷达报告已生成！")
    print(f"双语完整版：{filepaths[0]}")
    print(f"中文版：{filepaths[1]}")
    print(f"English Version: {filepaths[2]}")
    print("="*60)
    print("\n报告概览 (中文):")
    print(cn_report[:1500] + "..." if len(cn_report) > 1500 else cn_report)
    
    return filepaths

if __name__ == "__main__":
    try:
        # 支持命令行参数
        if len(sys.argv) > 1:
            # 从命令行获取关键词
            keywords = [kw.strip() for kw in " ".join(sys.argv[1:]).split(",")]
        else:
            keywords = None
        
        filepaths = main(keywords)
        
    except KeyboardInterrupt:
        print("\n\n程序已被用户中断")
        sys.exit(0)
    except Exception as e:
        print(f"\n程序运行出错：{str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
