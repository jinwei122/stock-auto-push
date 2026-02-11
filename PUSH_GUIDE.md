# 🚀 GitHub 推送完整指南

## 📋 所有文件已准备完毕！

当前项目包含以下文件：
- ✅ `stock_monitor.py` - 股票监控核心脚本
- ✅ `requirements.txt` - Python 依赖
- ✅ `.github/workflows/daily_stock_report.yml` - GitHub Actions 自动化
- ✅ `README.md` - 详细使用文档
- ✅ `.gitignore` - Git 忽略文件
- ✅ `push_to_github.sh` - 自动推送脚本

---

## 🎯 推送到 GitHub（三种方法）

### **方法一：使用命令行（推荐）**

在**你的本地终端**（不是这里）打开项目文件夹，执行：

```bash
# 1. 进入项目目录
cd /mnt/workspace/Ds68Rm7xwKLahGj21Qm8KybsEK7Ekr

# 2. 配置 Git 用户信息（首次需要）
git config user.email "your_email@example.com"
git config user.name "jinwei122"

# 3. 添加所有文件
git add .

# 4. 提交
git commit -m "Initial commit: 股票自动监控推送系统"

# 5. 重命名分支为 main
git branch -M main

# 6. 推送到 GitHub（强制推送，因为远程是空仓库）
git push -u origin main --force
```

---

### **方法二：使用 GitHub Desktop（最简单）**

1. 下载并安装 [GitHub Desktop](https://desktop.github.com/)
2. 打开 GitHub Desktop，点击 `File` → `Add Local Repository`
3. 选择项目文件夹 `/mnt/workspace/Ds68Rm7xwKLahGj21Qm8KybsEK7Ekr`
4. 在左下角输入提交信息："Initial commit"
5. 点击 `Commit to master`
6. 点击 `Publish branch` 或 `Push origin`

---

### **方法三：重新克隆远程仓库（最保险）**

如果以上方法都失败，可以重新开始：

```bash
# 1. 克隆你的空仓库
git clone https://github.com/jinwei122/stock-auto-push.git

# 2. 复制所有项目文件到克隆的文件夹
cp -r /mnt/workspace/Ds68Rm7xwKLahGj21Qm8KybsEK7Ekr/* stock-auto-push/

# 3. 进入仓库目录
cd stock-auto-push

# 4. 添加并提交
git add .
git commit -m "Initial commit: 股票自动监控推送系统"

# 5. 推送
git push origin main
```

---

## 🔑 身份验证问题

如果推送时提示 `Authentication failed`，说明需要配置身份验证。

### **HTTPS 推送（推荐）**

GitHub 现在不支持密码认证，需要使用 **Personal Access Token**：

1. 访问 https://github.com/settings/tokens
2. 点击 `Generate new token` → `Generate new token (classic)`
3. 勾选权限：`repo` (全选)
4. 点击 `Generate token`，复制生成的 Token
5. 推送时，用户名填 `jinwei122`，密码填**刚才复制的 Token**

### **SSH 推送（更方便）**

```bash
# 1. 生成 SSH 密钥
ssh-keygen -t ed25519 -C "your_email@example.com"

# 2. 复制公钥
cat ~/.ssh/id_ed25519.pub

# 3. 添加到 GitHub
# 访问 https://github.com/settings/ssh/new
# 粘贴公钥内容

# 4. 修改远程仓库地址为 SSH
cd /mnt/workspace/Ds68Rm7xwKLahGj21Qm8KybsEK7Ekr
git remote set-url origin git@github.com:jinwei122/stock-auto-push.git

# 5. 推送
git push -u origin main --force
```

---

## ✅ 推送成功后的下一步

一旦推送成功，请按以下步骤完成配置：

### **1. 配置微信推送**

#### 使用 Server酱（推荐新手）

1. 访问 https://sct.ftqq.com/
2. 微信扫码登录
3. 复制你的 `SendKey`
4. 在 GitHub 仓库页面：
   - 点击 `Settings` → `Secrets and variables` → `Actions`
   - 点击 `New repository secret`
   - **Name**: `SERVERCHAN_KEY`
   - **Value**: 粘贴你的 SendKey
   - 点击 `Add secret`

#### 使用 WxPusher（高级）

1. 访问 https://wxpusher.zjiecode.com/
2. 注册并创建应用，获取 `APP_TOKEN`
3. 关注 WxPusher 公众号，获取你的 `UID`
4. 在 GitHub Secrets 中添加：
   - `WXPUSHER_TOKEN` → 你的 APP_TOKEN
   - `WXPUSHER_UID` → 你的 UID

### **2. 启用 GitHub Actions**

1. 进入仓库 https://github.com/jinwei122/stock-auto-push
2. 点击 `Actions` 标签
3. 如果显示黄色提示，点击 `I understand my workflows, go ahead and enable them`
4. 在左侧找到 `每日股票监控推送`
5. 点击右上角 `Enable workflow`

### **3. 手动测试**

1. 在 Actions 页面，点击 `每日股票监控推送`
2. 点击右侧 `Run workflow` 下拉菜单
3. 点击绿色按钮 `Run workflow`
4. 等待 1-2 分钟，查看运行结果
5. 检查微信是否收到推送消息

---

## 🎊 完成！

如果一切顺利，你将每天早上 8:00 收到 VRT、PLTR、CLSK 三只股票的监控报告！

---

## ❓ 遇到问题？

### Q1: 推送失败 `Authentication failed`
**A**: 使用 Personal Access Token 代替密码，参考上面的"身份验证问题"部分

### Q2: Actions 运行失败
**A**: 
1. 检查 Secrets 是否配置正确（`SERVERCHAN_KEY` 或 `WXPUSHER_TOKEN`）
2. 查看 Actions 日志，找到具体错误信息

### Q3: 没收到微信推送
**A**:
1. 确认 Server酱/WxPusher 配置正确
2. 检查微信是否关注了对应的公众号
3. 查看 Actions 日志，确认推送是否成功

### Q4: 想修改推送时间
**A**: 编辑 `.github/workflows/daily_stock_report.yml`，修改 `cron` 表达式

---

**祝你使用愉快！📈**
