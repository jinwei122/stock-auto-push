# 📤 GitHub 手动上传指南

## 🎯 快速上传方法

由于网络限制，请使用 GitHub 网页直接上传文件。

### 方法一：逐个创建文件（推荐）

访问：https://github.com/jinwei122/stock-auto-push

#### 步骤 1：创建 `.github/workflows/daily_stock_report.yml`

1. 点击 `Add file` → `Create new file`
2. 文件名输入：`.github/workflows/daily_stock_report.yml`
3. 复制本地文件 `/mnt/workspace/Ds68Rm7xwKLahGj21Qm8KybsEK7Ekr/.github/workflows/daily_stock_report.yml` 的内容
4. 点击 `Commit changes`

#### 步骤 2：创建 `stock_monitor.py`

1. 点击 `Add file` → `Create new file`
2. 文件名输入：`stock_monitor.py`
3. 复制本地文件内容
4. 点击 `Commit changes`

#### 步骤 3：创建 `requirements.txt`

文件名：`requirements.txt`
内容：
```
requests>=2.31.0
pytz>=2024.1
```

#### 步骤 4：创建 `README.md`

文件名：`README.md`
复制本地文件内容

#### 步骤 5：创建 `.gitignore`

文件名：`.gitignore`
复制本地文件内容

---

### 方法二：批量上传（更快）

1. 在 GitHub 仓库页面，点击 `Add file` → `Upload files`
2. 将以下文件拖拽到上传区域：
   - `stock_monitor.py`
   - `requirements.txt`
   - `README.md`
   - `.gitignore`
   - `PUSH_GUIDE.md`
3. `.github/workflows/daily_stock_report.yml` 需要单独创建（因为 GitHub 不允许直接上传隐藏文件夹）
4. 点击 `Commit changes`

---

## 📋 文件清单

所有文件都在：`/mnt/workspace/Ds68Rm7xwKLahGj21Qm8KybsEK7Ekr/`

必需文件（共6个）：
- ✅ `.github/workflows/daily_stock_report.yml` - GitHub Actions 配置
- ✅ `stock_monitor.py` - 核心脚本
- ✅ `requirements.txt` - Python 依赖
- ✅ `README.md` - 使用文档
- ✅ `.gitignore` - Git 忽略规则
- ✅ `PUSH_GUIDE.md` - 推送指南（可选）

---

## ✅ 上传完成后的配置

### 1. 配置微信推送

#### 使用 Server酱（推荐）

1. 访问 https://sct.ftqq.com/
2. 微信扫码登录，复制 `SendKey`
3. 在 GitHub 仓库：
   - `Settings` → `Secrets and variables` → `Actions`
   - `New repository secret`
   - Name: `SERVERCHAN_KEY`
   - Value: 粘贴你的 SendKey
   - `Add secret`

#### 使用 WxPusher

1. 访问 https://wxpusher.zjiecode.com/
2. 创建应用获取 `APP_TOKEN`
3. 关注公众号获取 `UID`
4. 在 GitHub Secrets 添加：
   - `WXPUSHER_TOKEN`
   - `WXPUSHER_UID`

### 2. 启用 GitHub Actions

1. 进入仓库 → `Actions` 标签
2. 点击 `I understand my workflows, go ahead and enable them`
3. 选择 `每日股票监控推送` → `Enable workflow`

### 3. 手动测试

1. `Actions` → `每日股票监控推送`
2. `Run workflow` → `Run workflow`
3. 等待运行完成，检查微信推送

---

## 🎊 完成！

每天早上 8:00 你将收到 VRT、PLTR、CLSK 三只股票的监控报告！
