# -*- coding: utf-8 -*-
"""
报告生成模块
生成共识信息报告并保存到文件
"""

from datetime import datetime
import os

def generate_consensus_report(scores):
    """生成共识信息报告"""
    report_lines = [
        "=" * 60,
        "CONSENSUS RADAR REPORT",
        f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "=" * 60,
        ""
    ]
    
    # 按 CI 分数排序
    sorted_scores = sorted(scores.items(), key=lambda x: x[1]['ci_score'], reverse=True)
    
    report_lines.append("TOP CONSENSUS THEMES:")
    report_lines.append("-" * 40)
    
    for i, (keyword, score_info) in enumerate(sorted_scores, 1):
        report_lines.extend([
            f"{i}. {keyword.upper()}",
            f"   CI Score: {score_info['ci_score']}/10",
            f"   Avg Sentiment: {'Positive' if score_info['avg_sentiment'] >= 0 else 'Negative'} ({score_info['avg_sentiment']})",
            f"   Geographic Coverage: {', '.join(score_info['geographic_coverage']) or 'Global'}",
            f"   Total Mentions: {score_info['total_mentions']}",
            f"   Emotion Consistency: {score_info['consistency']*100:.1f}%",
            f"   Data Sources:",
            f"     - Google Trends: {score_info['sources']['google_trends']}",
            f"     - Baidu Index: {score_info['sources']['baidu_index']}",
            f"     - Reddit Posts: {score_info['sources']['reddit_posts']}",
            ""
        ])
    
    # 高潜力主题识别 (>6.5 分)
    high_potential = [item for item in sorted_scores if item[1]['ci_score'] > 6.5]
    if high_potential:
        report_lines.append("HIGH-POTENTIAL EMERGING CONSENSUS:")
        report_lines.append("-" * 40)
        for keyword, score_info in high_potential:
            report_lines.append(f"* {keyword} - Strong consensus forming (Score: {score_info['ci_score']})")
        report_lines.append("")
    
    # 全球关注度最高的主题
    most_geographic = sorted(sorted_scores, key=lambda x: len(x[1]['geographic_coverage']), reverse=True)[:3]
    if most_geographic:
        report_lines.append("MOST GLOBALLY COVERED THEMES:")
        report_lines.append("-" * 40)
        for keyword, score_info in most_geographic:
            coverage_count = len(score_info['geographic_coverage'])
            report_lines.append(f"+ {keyword} - Covered in {coverage_count} major regions")
        report_lines.append("")
    
    # 风险警示（高分化情绪）
    polarized_topics = [item for item in sorted_scores 
                       if abs(item[1]['avg_sentiment']) > 0.5 and item[1]['consistency'] < 0.3]
    if polarized_topics:
        report_lines.append("POLARIZED TOPICS WARNING:")
        report_lines.append("-" * 40)
        for keyword, score_info in polarized_topics:
            report_lines.append(f"! {keyword} - High emotional polarization detected")
        report_lines.append("")
    
    return "\n".join(report_lines)

def save_report_to_file(report_content, filename=None, output_dir="./"):
    """保存报告到文件"""
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)
    
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"consensus_radar_report_{timestamp}.txt"
    
    # 完整路径
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(report_content)
    
    return filepath
