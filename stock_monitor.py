#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
三位一体股票深度研报 - 每日自动推送版
监控 VRT, PLTR, CLSK 三只股票
包含：财报分析 + 华尔街评级 + 多空争论 + 投资建议
"""

import os
import sys
import json
import requests
from datetime import datetime
import pytz
import time

# 股票配置
STOCKS = {
    'VRT': {
        'name': 'Vertiv Holdings',
        'sector': 'AI Infrastructure'
    },
    'PLTR': {
        'name': 'Palantir Technologies',
        'sector': 'AI Software'
    },
    'CLSK': {
        'name': 'CleanSpark',
        'sector': 'Bitcoin Mining'
    }
}

# 推送配置
SERVERCHAN_KEY = os.getenv('SERVERCHAN_KEY', '')
WXPUSHER_TOKEN = os.getenv('WXPUSHER_TOKEN', '')
WXPUSHER_UID = os.getenv('WXPUSHER_UID', '')


def get_stock_quote(symbol):
    """获取股票实时报价"""
    try:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()
        
        if 'chart' in data and 'result' in data['chart']:
            result = data['chart']['result'][0]
            meta = result['meta']
            
            current_price = meta.get('regularMarketPrice', 0)
            previous_close = meta.get('previousClose', 0)
            change = current_price - previous_close
            change_percent = (change / previous_close * 100) if previous_close else 0
            
            return {
                'price': round(current_price, 2),
                'change': round(change, 2),
                'change_percent': round(change_percent, 2),
                'previous_close': round(previous_close, 2),
                'volume': meta.get('regularMarketVolume', 0),
                'day_high': round(meta.get('regularMarketDayHigh', 0), 2),
                'day_low': round(meta.get('regularMarketDayLow', 0), 2),
                'market_cap': meta.get('marketCap', 'N/A')
            }
    except Exception as e:
        print(f"Error getting quote for {symbol}: {str(e)}")
        return None


def get_analyst_ratings(symbol):
    """获取分析师评级（模拟华尔街共识）"""
    try:
        # 使用 Yahoo Finance 的统计数据
        url = f"https://query2.finance.yahoo.com/v10/finance/quoteSummary/{symbol}"
        params = {'modules': 'financialData,recommendationTrend'}
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, params=params, timeout=10)
        data = response.json()
        
        if 'quoteSummary' in data and data['quoteSummary']['result']:
            result = data['quoteSummary']['result'][0]
            
            # 目标价
            financial_data = result.get('financialData', {})
            target_high = financial_data.get('targetHighPrice', {}).get('raw', 0)
            target_low = financial_data.get('targetLowPrice', {}).get('raw', 0)
            target_median = financial_data.get('targetMedianPrice', {}).get('raw', 0)
            target_mean = financial_data.get('targetMeanPrice', {}).get('raw', 0)
            
            # 评级趋势
            rec_trend = result.get('recommendationTrend', {}).get('trend', [])
            if rec_trend:
                latest = rec_trend[0]
                strong_buy = latest.get('strongBuy', 0)
                buy = latest.get('buy', 0)
                hold = latest.get('hold', 0)
                sell = latest.get('sell', 0)
                strong_sell = latest.get('strongSell', 0)
                
                total = strong_buy + buy + hold + sell + strong_sell
                
                # 计算共识评级
                if total > 0:
                    score = (strong_buy * 5 + buy * 4 + hold * 3 + sell * 2 + strong_sell * 1) / total
                    if score >= 4.5:
                        consensus = "强烈买入"
                    elif score >= 3.5:
                        consensus = "买入"
                    elif score >= 2.5:
                        consensus = "持有"
                    elif score >= 1.5:
                        consensus = "卖出"
                    else:
                        consensus = "强烈卖出"
                else:
                    consensus = "无评级"
                
                return {
                    'target_high': round(target_high, 2) if target_high else 0,
                    'target_low': round(target_low, 2) if target_low else 0,
                    'target_median': round(target_median, 2) if target_median else 0,
                    'target_mean': round(target_mean, 2) if target_mean else 0,
                    'consensus': consensus,
                    'strong_buy': strong_buy,
                    'buy': buy,
                    'hold': hold,
                    'sell': sell,
                    'strong_sell': strong_sell,
                    'total_analysts': total
                }
        
        return None
    except Exception as e:
        print(f"Error getting ratings for {symbol}: {str(e)}")
        return None


def get_financial_metrics(symbol):
    """获取财务指标"""
    try:
        url = f"https://query2.finance.yahoo.com/v10/finance/quoteSummary/{symbol}"
        params = {'modules': 'defaultKeyStatistics,financialData'}
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, params=params, timeout=10)
        data = response.json()
        
        if 'quoteSummary' in data and data['quoteSummary']['result']:
            result = data['quoteSummary']['result'][0]
            key_stats = result.get('defaultKeyStatistics', {})
            financial = result.get('financialData', {})
            
            return {
                'pe_ratio': round(key_stats.get('forwardPE', {}).get('raw', 0), 2),
                'revenue_growth': round(financial.get('revenueGrowth', {}).get('raw', 0) * 100, 2),
                'profit_margin': round(financial.get('profitMargins', {}).get('raw', 0) * 100, 2),
                'debt_to_equity': round(financial.get('debtToEquity', {}).get('raw', 0), 2),
                'recommendation': financial.get('recommendationKey', 'N/A')
            }
    except Exception as e:
        print(f"Error getting metrics for {symbol}: {str(e)}")
        return None


def get_recent_news(symbol, limit=3):
    """获取最新新闻"""
    try:
        url = f"https://query2.finance.yahoo.com/v1/finance/search"
        params = {'q': symbol, 'newsCount': limit}
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, params=params, timeout=10)
        data = response.json()
        
        news_items = []
        if 'news' in data:
            for item in data['news'][:limit]:
                news_items.append({
                    'title': item.get('title', ''),
                    'publisher': item.get('publisher', ''),
                    'link': item.get('link', '')
                })
        return news_items
    except Exception as e:
        print(f"Error getting news for {symbol}: {str(e)}")
        return []


def calculate_recommendation(symbol, quote, ratings, metrics):
    """计算投资建议和评分"""
    score = 0
    max_score = 5
    
    if not quote or not ratings:
        return {
            'score': 0,
            'rating': '数据不足',
            'emoji': '❓',
            'buy_price': 0,
            'target_price': 0,
            'stop_loss': 0
        }
    
    # 评分维度1: 分析师共识 (0-1.5分)
    consensus_map = {
        '强烈买入': 1.5,
        '买入': 1.0,
        '持有': 0.5,
        '卖出': -0.5,
        '强烈卖出': -1.0
    }
    score += consensus_map.get(ratings['consensus'], 0)
    
    # 评分维度2: 目标价潜力 (0-1.5分)
    if ratings['target_median'] > 0:
        upside = (ratings['target_median'] - quote['price']) / quote['price'] * 100
        if upside > 30:
            score += 1.5
        elif upside > 15:
            score += 1.0
        elif upside > 5:
            score += 0.5
        elif upside > -5:
            score += 0.0
        else:
            score -= 0.5
    
    # 评分维度3: 价格动能 (0-1分)
    if quote['change_percent'] > 3:
        score += 1.0
    elif quote['change_percent'] > 0:
        score += 0.5
    elif quote['change_percent'] > -3:
        score += 0.0
    else:
        score -= 0.5
    
    # 评分维度4: 财务健康 (0-1分)
    if metrics:
        if metrics['revenue_growth'] > 50:
            score += 1.0
        elif metrics['revenue_growth'] > 20:
            score += 0.5
    
    # 转换为5星评级
    stars = max(0, min(5, score))
    
    if stars >= 4.0:
        rating = "强烈推荐"
        emoji = "⭐⭐⭐⭐⭐"
    elif stars >= 3.0:
        rating = "推荐"
        emoji = "⭐⭐⭐⭐"
    elif stars >= 2.0:
        rating = "中性观望"
        emoji = "⭐⭐⭐"
    elif stars >= 1.0:
        rating = "谨慎"
        emoji = "⭐⭐"
    else:
        rating = "不推荐"
        emoji = "⭐"
    
    # 计算建议价位
    if ratings['target_median'] > 0:
        buy_price = round(quote['price'] * 0.95, 2)  # 当前价的95%
        target_price = round(ratings['target_median'], 2)
        stop_loss = round(quote['price'] * 0.90, 2)  # 止损10%
    else:
        buy_price = target_price = stop_loss = 0
    
    return {
        'score': round(stars, 1),
        'rating': rating,
        'emoji': emoji,
        'buy_price': buy_price,
        'target_price': target_price,
        'stop_loss': stop_loss
    }


def generate_trinity_report():
    """生成三位一体深度研报"""
    beijing_tz = pytz.timezone('Asia/Shanghai')
    now = datetime.now(beijing_tz)
    date_str = now.strftime('%Y年%m月%d日 %H:%M')
    
    report = f"# 📊 三位一体深度研报\n\n"
    report += f"**{date_str}** | VRT · PLTR · CLSK\n\n"
    report += "=" * 50 + "\n\n"
    
    # 生成每只股票的深度分析
    for symbol, info in STOCKS.items():
        print(f"正在分析 {symbol}...")
        
        # 获取数据
        quote = get_stock_quote(symbol)
        ratings = get_analyst_ratings(symbol)
        metrics = get_financial_metrics(symbol)
        news = get_recent_news(symbol, 3)
        recommendation = calculate_recommendation(symbol, quote, ratings, metrics)
        
        if not quote:
            report += f"## ❌ {symbol} - 数据获取失败\n\n"
            continue
        
        # 标题和基本信息
        emoji = "🟢" if quote['change'] >= 0 else "🔴"
        report += f"## {emoji} {symbol} - {info['name']}\n\n"
        report += f"**行业**: {info['sector']} | **推荐度**: {recommendation['emoji']} {recommendation['rating']}\n\n"
        
        # 1. 实时行情
        report += f"### 💰 实时行情\n\n"
        report += f"- **当前价格**: ${quote['price']}\n"
        report += f"- **涨跌额**: ${quote['change']} ({quote['change_percent']:+.2f}%)\n"
        report += f"- **昨日收盘**: ${quote['previous_close']}\n"
        report += f"- **日内区间**: ${quote['day_low']} - ${quote['day_high']}\n"
        report += f"- **成交量**: {quote['volume']:,}\n\n"
        
        # 2. 华尔街评级
        if ratings:
            report += f"### 📈 华尔街分析师评级\n\n"
            report += f"- **共识评级**: {ratings['consensus']}\n"
            report += f"- **分析师人数**: {ratings['total_analysts']} 位\n"
            report += f"- **评级分布**: "
            report += f"强烈买入({ratings['strong_buy']}) · "
            report += f"买入({ratings['buy']}) · "
            report += f"持有({ratings['hold']}) · "
            report += f"卖出({ratings['sell']}) · "
            report += f"强烈卖出({ratings['strong_sell']})\n"
            
            if ratings['target_median'] > 0:
                upside = (ratings['target_median'] - quote['price']) / quote['price'] * 100
                report += f"- **目标价区间**: ${ratings['target_low']} - ${ratings['target_high']}\n"
                report += f"- **目标价中位数**: ${ratings['target_median']} (潜在涨幅: {upside:+.1f}%)\n"
            report += "\n"
        
        # 3. 财务指标
        if metrics:
            report += f"### 📊 关键财务指标\n\n"
            report += f"- **市盈率 (P/E)**: {metrics['pe_ratio']}\n"
            report += f"- **营收增长率**: {metrics['revenue_growth']:+.1f}%\n"
            report += f"- **利润率**: {metrics['profit_margin']:.1f}%\n"
            if metrics['debt_to_equity'] > 0:
                report += f"- **负债权益比**: {metrics['debt_to_equity']}\n"
            report += "\n"
        
        # 4. 多空观点（基于数据推断）
        report += f"### 🐂🐻 多空观点\n\n"
        
        # 多头观点
        report += f"**🐂 多头论点**:\n"
        bull_points = []
        if quote['change_percent'] > 0:
            bull_points.append(f"股价今日上涨 {quote['change_percent']:.2f}%，市场情绪积极")
        if ratings and ratings['consensus'] in ['强烈买入', '买入']:
            bull_points.append(f"{ratings['total_analysts']} 位分析师共识为'{ratings['consensus']}'")
        if metrics and metrics['revenue_growth'] > 20:
            bull_points.append(f"营收强劲增长 {metrics['revenue_growth']:.1f}%")
        if ratings and ratings['target_median'] > quote['price']:
            upside = (ratings['target_median'] - quote['price']) / quote['price'] * 100
            bull_points.append(f"目标价 ${ratings['target_median']} 暗示 {upside:.1f}% 上涨空间")
        
        if bull_points:
            for point in bull_points:
                report += f"- {point}\n"
        else:
            report += f"- 当前缺乏明显利好信号\n"
        
        report += "\n"
        
        # 空头观点
        report += f"**🐻 空头论点**:\n"
        bear_points = []
        if quote['change_percent'] < -3:
            bear_points.append(f"股价今日下跌 {abs(quote['change_percent']):.2f}%，短期承压")
        if metrics and metrics['pe_ratio'] > 40:
            bear_points.append(f"市盈率 {metrics['pe_ratio']} 较高，估值偏贵")
        if ratings and ratings['sell'] + ratings['strong_sell'] > ratings['buy'] + ratings['strong_buy']:
            bear_points.append(f"部分分析师给予卖出评级")
        if ratings and ratings['target_median'] < quote['price']:
            downside = (quote['price'] - ratings['target_median']) / quote['price'] * 100
            bear_points.append(f"目标价低于当前价 {downside:.1f}%")
        
        if bear_points:
            for point in bear_points:
                report += f"- {point}\n"
        else:
            report += f"- 当前未见明显利空因素\n"
        
        report += "\n"
        
        # 5. 最新动态
        if news:
            report += f"### 📰 最新动态\n\n"
            for i, item in enumerate(news, 1):
                report += f"{i}. **{item['title']}**\n"
                report += f"   来源: {item['publisher']}\n"
            report += "\n"
        
        # 6. 投资建议
        report += f"### ✅ 投资建议\n\n"
        report += f"- **综合评分**: {recommendation['emoji']} {recommendation['score']}/5.0 ({recommendation['rating']})\n"
        
        if recommendation['buy_price'] > 0:
            report += f"- **建议买入价**: ${recommendation['buy_price']} 以下\n"
            report += f"- **目标价位**: ${recommendation['target_price']}\n"
            report += f"- **止损位**: ${recommendation['stop_loss']}\n"
        
        # 根据评分给出具体建议
        if recommendation['score'] >= 4.0:
            report += f"\n💡 **操作建议**: 当前是较好的配置时机，可考虑分批建仓。\n"
        elif recommendation['score'] >= 3.0:
            report += f"\n💡 **操作建议**: 可适度配置，建议等待回调至建议价位入场。\n"
        elif recommendation['score'] >= 2.0:
            report += f"\n💡 **操作建议**: 观望为主，等待更明确信号。\n"
        else:
            report += f"\n💡 **操作建议**: 风险较高,建议谨慎或暂时回避。\n"
        
        report += "\n" + "-" * 50 + "\n\n"
        
        # 避免请求过快
        time.sleep(1)
    
    # 总结
    report += f"## 📌 总结与配置建议\n\n"
    report += f"**数据来源**: Yahoo Finance\n"
    report += f"**更新时间**: {date_str}\n"
    report += f"**下次推送**: 明日早 8:00\n\n"
    report += f"⚠️ **风险提示**: 以上分析仅供参考,不构成投资建议。投资有风险,决策需谨慎。\n"
    
    return report


def send_serverchan(title, content):
    """通过 Server酱 推送"""
    if not SERVERCHAN_KEY:
        return False
    
    url = f"https://sctapi.ftqq.com/{SERVERCHAN_KEY}.send"
    data = {"title": title, "desp": content}
    
    try:
        response = requests.post(url, data=data, timeout=10)
        result = response.json()
        if result.get('code') == 0:
            print("✅ Server酱推送成功")
            return True
        else:
            print(f"❌ Server酱推送失败: {result.get('message')}")
            return False
    except Exception as e:
        print(f"❌ Server酱推送异常: {str(e)}")
        return False


def send_wxpusher(title, content):
    """通过 WxPusher 推送"""
    if not WXPUSHER_TOKEN or not WXPUSHER_UID:
        return False
    
    url = "https://wxpusher.zjiecode.com/api/send/message"
    data = {
        "appToken": WXPUSHER_TOKEN,
        "content": content,
        "summary": title,
        "contentType": 3,  # 3=markdown
        "uids": [WXPUSHER_UID]
    }
    
    try:
        response = requests.post(url, json=data, timeout=10)
        result = response.json()
        if result.get('code') == 1000:
            print("✅ WxPusher推送成功")
            return True
        else:
            print(f"❌ WxPusher推送失败: {result.get('msg')}")
            return False
    except Exception as e:
        print(f"❌ WxPusher推送异常: {str(e)}")
        return False


def main():
    print("=" * 60)
    print("🚀 开始生成三位一体深度研报...")
    print("=" * 60)
    
    # 生成报告
    report = generate_trinity_report()
    
    # 打印到控制台
    print("\n" + report)
    
    # 推送到微信
    title = "📊 VRT/PLTR/CLSK 三位一体深度研报"
    
    success = False
    
    # 优先 Server酱
    if SERVERCHAN_KEY:
        if send_serverchan(title, report):
            success = True
    
    # 备用 WxPusher
    if not success and WXPUSHER_TOKEN:
        if send_wxpusher(title, report):
            success = True
    
    if not success:
        print("\n❌ 推送失败！请检查配置。")
        sys.exit(1)
    else:
        print("\n✅ 研报生成并推送成功！")


if __name__ == "__main__":
    main()
