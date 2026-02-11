#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
股票监控自动推送脚本
监控 VRT, PLTR, CLSK 三只股票的最新动态
支持 Server酱 和 WxPusher 推送到微信
"""

import os
import sys
import json
import requests
from datetime import datetime
import pytz

# 股票代码列表
STOCKS = {
    'VRT': 'Vertiv Holdings',
    'PLTR': 'Palantir Technologies',
    'CLSK': 'CleanSpark'
}

# 推送配置
SERVERCHAN_KEY = os.getenv('SERVERCHAN_KEY', '')  # Server酱 SendKey
WXPUSHER_TOKEN = os.getenv('WXPUSHER_TOKEN', '')  # WxPusher APP_TOKEN
WXPUSHER_UID = os.getenv('WXPUSHER_UID', '')      # WxPusher 用户UID


def get_stock_data(symbol):
    """
    获取股票实时数据
    使用 Yahoo Finance API
    """
    try:
        # Yahoo Finance API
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
                'symbol': symbol,
                'name': STOCKS.get(symbol, symbol),
                'price': round(current_price, 2),
                'change': round(change, 2),
                'change_percent': round(change_percent, 2),
                'previous_close': round(previous_close, 2),
                'volume': meta.get('regularMarketVolume', 0),
                'market_cap': meta.get('marketCap', 'N/A')
            }
    except Exception as e:
        print(f"Error fetching {symbol}: {str(e)}")
        return None


def get_stock_news(symbol):
    """
    获取股票最新新闻（前3条）
    """
    try:
        url = f"https://query1.finance.yahoo.com/v1/finance/search?q={symbol}"
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()
        
        news_items = []
        if 'news' in data:
            for item in data['news'][:3]:  # 只取前3条
                news_items.append({
                    'title': item.get('title', ''),
                    'publisher': item.get('publisher', ''),
                    'link': item.get('link', '')
                })
        return news_items
    except Exception as e:
        print(f"Error fetching news for {symbol}: {str(e)}")
        return []


def format_report():
    """
    生成每日报告
    """
    beijing_tz = pytz.timezone('Asia/Shanghai')
    now = datetime.now(beijing_tz)
    date_str = now.strftime('%Y年%m月%d日 %H:%M')
    
    report = f"📊 **股票监控日报** - {date_str}\n\n"
    report += "=" * 50 + "\n\n"
    
    # 获取三只股票数据
    for symbol in STOCKS.keys():
        stock_data = get_stock_data(symbol)
        if not stock_data:
            continue
        
        # 格式化股票信息
        emoji = "🔴" if stock_data['change'] < 0 else "🟢"
        report += f"{emoji} **{stock_data['symbol']} - {stock_data['name']}**\n"
        report += f"   当前价格: ${stock_data['price']}\n"
        report += f"   涨跌额: ${stock_data['change']} ({stock_data['change_percent']}%)\n"
        report += f"   昨收价: ${stock_data['previous_close']}\n"
        report += f"   成交量: {stock_data['volume']:,}\n"
        
        # 获取新闻
        news = get_stock_news(symbol)
        if news:
            report += f"\n   📰 **最新动态**:\n"
            for i, item in enumerate(news, 1):
                report += f"   {i}. {item['title']}\n"
                report += f"      来源: {item['publisher']}\n"
        
        report += "\n" + "-" * 50 + "\n\n"
    
    report += "\n💡 数据来源: Yahoo Finance\n"
    report += "⏰ 下次更新: 明日早8:00\n"
    
    return report


def send_serverchan(title, content):
    """
    通过 Server酱 推送到微信
    """
    if not SERVERCHAN_KEY:
        print("Server酱 SendKey 未配置")
        return False
    
    url = f"https://sctapi.ftqq.com/{SERVERCHAN_KEY}.send"
    data = {
        "title": title,
        "desp": content
    }
    
    try:
        response = requests.post(url, data=data, timeout=10)
        result = response.json()
        if result.get('code') == 0:
            print("Server酱推送成功")
            return True
        else:
            print(f"Server酱推送失败: {result.get('message')}")
            return False
    except Exception as e:
        print(f"Server酱推送异常: {str(e)}")
        return False


def send_wxpusher(title, content):
    """
    通过 WxPusher 推送到微信
    """
    if not WXPUSHER_TOKEN or not WXPUSHER_UID:
        print("WxPusher 配置不完整")
        return False
    
    url = "https://wxpusher.zjiecode.com/api/send/message"
    data = {
        "appToken": WXPUSHER_TOKEN,
        "content": content,
        "summary": title,
        "contentType": 1,  # 1=文本，2=html，3=markdown
        "uids": [WXPUSHER_UID]
    }
    
    try:
        response = requests.post(url, json=data, timeout=10)
        result = response.json()
        if result.get('code') == 1000:
            print("WxPusher推送成功")
            return True
        else:
            print(f"WxPusher推送失败: {result.get('msg')}")
            return False
    except Exception as e:
        print(f"WxPusher推送异常: {str(e)}")
        return False


def main():
    """
    主函数
    """
    print("=" * 60)
    print("开始生成股票监控报告...")
    print("=" * 60)
    
    # 生成报告
    report = format_report()
    print(report)
    
    # 推送到微信
    title = "📊 VRT/PLTR/CLSK 股票监控日报"
    
    success = False
    
    # 优先使用 Server酱
    if SERVERCHAN_KEY:
        if send_serverchan(title, report):
            success = True
    
    # 如果 Server酱 失败，尝试 WxPusher
    if not success and WXPUSHER_TOKEN:
        if send_wxpusher(title, report):
            success = True
    
    if not success:
        print("\n❌ 推送失败！请检查配置。")
        sys.exit(1)
    else:
        print("\n✅ 推送成功！")


if __name__ == "__main__":
    main()
