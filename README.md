# 📊 股票自动监控推送系统

每日北京时间早8点自动推送 **VRT、PLTR、CLSK** 三只股票的最新动态到微信。

## 🌟 功能特性

- ✅ 每日定时推送股票价格、涨跌幅、成交量
- ✅ 自动抓取最新3条相关新闻
- ✅ 支持 **Server酱** 和 **WxPusher** 两种推送方式
- ✅ 基于 GitHub Actions，完全免费
- ✅ 无需服务器，自动运行

---

## 📦 快速开始

### **第一步：Fork 本项目**

1. 点击右上角 `Fork` 按钮，将项目复制到你的 GitHub 账号
2. Fork 完成后，进入你自己的仓库

### **第二步：选择推送方式**

你可以选择以下任意一种方式推送到微信：

#### **方式一：Server酱（推荐新手）**

**优点**：配置简单，一个 Key 搞定

**步骤**：

1. 访问 [Server酱官网](https://sct.ftqq.com/)
2. 使用微信扫码登录
3. 绑定微信后，复制你的 `SendKey`
4. 在你的 GitHub 仓库中，进入 `Settings` → `Secrets and variables` → `Actions`
5. 点击 `New repository secret`，添加：
   - **Name**: `SERVERCHAN_KEY`
   - **Value**: 粘贴你的 SendKey

#### **方式二：WxPusher（推荐高级用户）**

**优点**：支持多用户推送，功能更强大

**步骤**：

1. 访问 [WxPusher官网](https://wxpusher.zjiecode.com/)
2. 注册并登录，创建一个应用
3. 获取 `APP_TOKEN`（在应用详情页）
4. 使用微信关注 WxPusher 公众号，获取你的 `UID`
5. 在 GitHub 仓库的 `Secrets` 中添加：
   - **Name**: `WXPUSHER_TOKEN` → **Value**: 你的 APP_TOKEN
   - **Name**: `WXPUSHER_UID` → **Value**: 你的 UID

### **第三步：启用 GitHub Actions**

1. 进入你的仓库，点击 `Actions` 标签
2. 如果提示 "Workflows aren't being run on this forked repository"，点击 `I understand my workflows, go ahead and enable them`
3. 在左侧找到 `每日股票监控推送` 工作流
4. 点击 `Enable workflow`

### **第四步：手动测试**

1. 在 `Actions` 页面，点击 `每日股票监控推送`
2. 点击右侧的 `Run workflow` → `Run workflow`
3. 等待执行完成（约1-2分钟）
4. 检查你的微信是否收到推送消息

---

## ⏰ 定时推送说明

- **推送时间**：每天北京时间早上 **8:00**
- **推送内容**：VRT、PLTR、CLSK 三只股票的实时价格、涨跌幅、成交量及最新新闻
- **数据来源**：Yahoo Finance

> **注意**：GitHub Actions 的定时任务可能有 5-15 分钟的延迟，这是 GitHub 的调度机制，属于正常现象。

---

## 🔧 自定义配置

### **修改股票列表**

编辑 `stock_monitor.py` 文件中的 `STOCKS` 字典：

```python
STOCKS = {
    'VRT': 'Vertiv Holdings',
    'PLTR': 'Palantir Technologies',
    'CLSK': 'CleanSpark',
    'AAPL': 'Apple',  # 添加新股票
    'TSLA': 'Tesla'   # 添加新股票
}
```

### **修改推送时间**

编辑 `.github/workflows/daily_stock_report.yml` 文件中的 `cron` 表达式：

```yaml
schedule:
  # 北京时间早8点 = UTC 0点
  - cron: '0 0 * * *'
  
  # 修改为北京时间下午3点（美股开盘） = UTC 7点
  # - cron: '0 7 * * *'
  
  # 修改为每12小时推送一次
  # - cron: '0 0,12 * * *'
```

**Cron 表达式格式**：`分钟 小时 日 月 星期`

**常用示例**：
- `0 0 * * *` - 每天 UTC 0点（北京时间早8点）
- `0 7 * * *` - 每天 UTC 7点（北京时间下午3点）
- `0 0,12 * * *` - 每天 UTC 0点和12点（北京时间早8点和晚8点）
- `0 1 * * 1-5` - 周一到周五 UTC 1点（北京时间早9点）

---

## 📱 推送消息示例

```
📊 股票监控日报 - 2026年02月11日 08:00
==================================================

🟢 VRT - Vertiv Holdings
   当前价格: $202.00
   涨跌额: $5.20 (2.64%)
   昨收价: $196.80
   成交量: 3,456,789

   📰 最新动态:
   1. Vertiv Reports Strong Q4 Earnings
      来源: Yahoo Finance
   2. AI Infrastructure Demand Boosts VRT
      来源: Bloomberg
   3. JP Morgan Maintains Overweight Rating
      来源: MarketWatch

--------------------------------------------------

🔴 PLTR - Palantir Technologies
   当前价格: $138.80
   涨跌额: -$3.50 (-2.46%)
   昨收价: $142.30
   成交量: 12,345,678

   📰 最新动态:
   1. Palantir Faces Valuation Concerns
      来源: CNBC
   2. Q4 Revenue Guidance Beats Expectations
      来源: Reuters
   3. Government Contracts Drive Growth
      来源: WSJ

--------------------------------------------------

💡 数据来源: Yahoo Finance
⏰ 下次更新: 明日早8:00
```

---

## ❓ 常见问题

### **1. 为什么没有收到推送？**

- 检查 GitHub Actions 是否成功运行（绿色✅表示成功）
- 确认 Secrets 配置正确（`SERVERCHAN_KEY` 或 `WXPUSHER_TOKEN`/`WXPUSHER_UID`）
- 查看 Actions 运行日志，查找错误信息

### **2. 推送时间不准确怎么办？**

GitHub Actions 的定时任务可能有延迟，这是平台限制。如果需要精准时间，建议使用云服务器。

### **3. 可以同时使用 Server酱 和 WxPusher 吗？**

可以！脚本会优先使用 Server酱，如果失败则尝试 WxPusher。

### **4. 如何停止推送？**

进入仓库 `Settings` → `Actions` → `General` → 关闭 `Allow all actions and reusable workflows`

### **5. 数据准确吗？**

数据来自 Yahoo Finance API，延迟约 15 分钟。如需实时数据，建议使用付费 API。

---

## 🛠️ 技术栈

- **Python 3.11**：主要编程语言
- **GitHub Actions**：自动化执行
- **Yahoo Finance API**：股票数据源
- **Server酱/WxPusher**：微信推送服务

---

## 📄 开源协议

MIT License - 自由使用、修改、分发

---

## 💡 进阶玩法

### **添加技术分析指标**

安装 `yfinance` 库，获取更详细的历史数据和技术指标：

```python
import yfinance as yf

# 获取股票对象
stock = yf.Ticker("VRT")

# 获取历史数据
hist = stock.history(period="1mo")

# 计算移动平均线
ma_20 = hist['Close'].rolling(window=20).mean()
ma_50 = hist['Close'].rolling(window=50).mean()
```

### **添加价格预警**

当股价突破某个阈值时，额外发送提醒：

```python
# 在 stock_monitor.py 中添加
PRICE_ALERTS = {
    'PLTR': {'target': 150, 'direction': 'above'},
    'CLSK': {'target': 15, 'direction': 'above'}
}

if stock_data['price'] > PRICE_ALERTS['PLTR']['target']:
    send_alert(f"🚨 PLTR 突破 ${PRICE_ALERTS['PLTR']['target']}!")
```

### **添加财报日历提醒**

在财报发布前一天额外推送提醒。

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📮 联系方式

如有问题，欢迎在 Issues 中提问。

---

**祝你投资顺利！📈**
