# -*- coding: utf-8 -*-
"""
报告生成模块
生成中英双语共识信息报告并保存到文件
"""

from datetime import datetime
import os

def generate_consensus_report_bilingual(scores):
    """生成中英双语共识信息报告"""
    
    # ========== 中文版 ==========
    cn_lines = [
        "=" * 60,
        "共识雷达报告",
        f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "=" * 60,
        ""
    ]
    
    # 按 CI 分数排序
    sorted_scores = sorted(scores.items(), key=lambda x: x[1]['ci_score'], reverse=True)
    
    cn_lines.append("🏆 热门共识主题:")
    cn_lines.append("-" * 40)
    
    for i, (keyword, score_info) in enumerate(sorted_scores, 1):
        sentiment_label = "正向" if score_info['avg_sentiment'] >= 0 else "负向"
        coverage = '、'.join(score_info['geographic_coverage']) if score_info['geographic_coverage'] else '全球'
        
        cn_lines.extend([
            f"{i}. {keyword.upper()}",
            f"   共识指数 (CI Score): {score_info['ci_score']}/10",
            f"   平均情绪：{sentiment_label} ({score_info['avg_sentiment']})",
            f"   地理覆盖：{coverage}",
            f"   总提及数：{score_info['total_mentions']}",
            f"   情绪一致性：{score_info['consistency']*100:.1f}%",
            f"   数据来源:",
            f"     - Google 趋势：{score_info['sources']['google_trends']}",
            f"     - 百度指数：{score_info['sources']['baidu_index']}",
            f"     - Reddit 帖子：{score_info['sources']['reddit_posts']}",
            ""
        ])
    
    # 高潜力主题识别 (>6.5 分)
    high_potential = [item for item in sorted_scores if item[1]['ci_score'] > 6.5]
    if high_potential:
        cn_lines.append("⭐ 高潜力新兴共识:")
        cn_lines.append("-" * 40)
        for keyword, score_info in high_potential:
            cn_lines.append(f"  * {keyword} - 强共识形成中 (得分：{score_info['ci_score']})")
        cn_lines.append("")
    
    # 全球关注度最高的主题
    most_geographic = sorted(sorted_scores, key=lambda x: len(x[1]['geographic_coverage']), reverse=True)[:3]
    if most_geographic:
        cn_lines.append("🌍 全球覆盖最广主题:")
        cn_lines.append("-" * 40)
        for keyword, score_info in most_geographic:
            coverage_count = len(score_info['geographic_coverage'])
            cn_lines.append(f"  + {keyword} - 覆盖 {coverage_count} 个主要区域")
        cn_lines.append("")
    
    # 风险警示（高分化情绪）
    polarized_topics = [item for item in sorted_scores 
                       if abs(item[1]['avg_sentiment']) > 0.5 and item[1]['consistency'] < 0.3]
    if polarized_topics:
        cn_lines.append("⚠️ 情绪极化风险警示:")
        cn_lines.append("-" * 40)
        for keyword, score_info in polarized_topics:
            cn_lines.append(f"  ! {keyword} - 检测到高度情绪极化")
        cn_lines.append("")
    
    # ========== 英文版 ==========
    en_lines = [
        "=" * 60,
        "CONSENSUS RADAR REPORT",
        f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "=" * 60,
        ""
    ]
    
    en_lines.append("TOP CONSENSUS THEMES:")
    en_lines.append("-" * 40)
    
    for i, (keyword, score_info) in enumerate(sorted_scores, 1):
        sentiment_label = 'Positive' if score_info['avg_sentiment'] >= 0 else 'Negative'
        coverage = ', '.join(score_info['geographic_coverage']) if score_info['geographic_coverage'] else 'Global'
        
        en_lines.extend([
            f"{i}. {keyword.upper()}",
            f"   CI Score: {score_info['ci_score']}/10",
            f"   Avg Sentiment: {sentiment_label} ({score_info['avg_sentiment']})",
            f"   Geographic Coverage: {coverage}",
            f"   Total Mentions: {score_info['total_mentions']}",
            f"   Emotion Consistency: {score_info['consistency']*100:.1f}%",
            f"   Data Sources:",
            f"     - Google Trends: {score_info['sources']['google_trends']}",
            f"     - Baidu Index: {score_info['sources']['baidu_index']}",
            f"     - Reddit Posts: {score_info['sources']['reddit_posts']}",
            ""
        ])
    
    # High-potential themes
    if high_potential:
        en_lines.append("HIGH-POTENTIAL EMERGING CONSENSUS:")
        en_lines.append("-" * 40)
        for keyword, score_info in high_potential:
            en_lines.append(f"  * {keyword} - Strong consensus forming (Score: {score_info['ci_score']})")
        en_lines.append("")
    
    # Most globally covered themes
    if most_geographic:
        en_lines.append("MOST GLOBALLY COVERED THEMES:")
        en_lines.append("-" * 40)
        for keyword, score_info in most_geographic:
            coverage_count = len(score_info['geographic_coverage'])
            en_lines.append(f"  + {keyword} - Covered in {coverage_count} major regions")
        en_lines.append("")
    
    # Polarized topics warning
    if polarized_topics:
        en_lines.append("POLARIZED TOPICS WARNING:")
        en_lines.append("-" * 40)
        for keyword, score_info in polarized_topics:
            en_lines.append(f"  ! {keyword} - High emotional polarization detected")
        en_lines.append("")
    
    # 合并中英双语报告
    full_report = "\n".join(cn_lines) + "\n\n" + "="*60 + "\n\n" + "\n".join(en_lines)
    
    return full_report, "\n".join(cn_lines), "\n".join(en_lines)

def generate_consensus_report(scores):
    """兼容旧版本：生成中英双语报告"""
    full_report, cn_report, en_report = generate_consensus_report_bilingual(scores)
    return full_report

def save_report_to_file(report_content, filename=None, output_dir="./", save_separate=True):
    """
    保存报告到文件
    
    Args:
        report_content: 报告内容（可以是字符串或三元组 (full, cn, en)）
        filename: 文件名
        output_dir: 输出目录
        save_separate: 是否分别保存中文版和英文版
    """
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # 如果是三元组，分别保存
    if isinstance(report_content, tuple) and len(report_content) == 3:
        full_report, cn_report, en_report = report_content
        
        # 保存双语完整版
        if not filename:
            filename = f"consensus_radar_report_bilingual_{timestamp}.txt"
        filepath = os.path.join(output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(full_report)
        
        # 分别保存中文版和英文版
        if save_separate:
            cn_filename = f"consensus_radar_report_cn_{timestamp}.txt"
            cn_filepath = os.path.join(output_dir, cn_filename)
            with open(cn_filepath, 'w', encoding='utf-8') as f:
                f.write(cn_report)
            
            en_filename = f"consensus_radar_report_en_{timestamp}.txt"
            en_filepath = os.path.join(output_dir, en_filename)
            with open(en_filepath, 'w', encoding='utf-8') as f:
                f.write(en_report)
            
            return filepath, cn_filepath, en_filepath
        
        return filepath
    
    else:
        # 兼容旧版本：单一文件
        if not filename:
            filename = f"consensus_radar_report_{timestamp}.txt"
        filepath = os.path.join(output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report_content)
        return filepath
