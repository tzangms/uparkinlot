# Taipei Parking Skill - Distribution Guide

這份文件說明如何打包和分享這個 skill 給其他人使用。

## 🎯 三種分享方式

### 方式 1：直接分享 Git Repository（最簡單）⭐

**適合：** 開源專案、團隊協作、快速分享

**步驟：**

1. **確保 skill 已 commit 到 git**
   ```bash
   git add .claude/skills/taipei-parking/
   git commit -m "Add taipei-parking skill"
   git push
   ```

2. **其他人使用：**
   ```bash
   # Clone 你的專案
   git clone https://github.com/tzangms/parkinlots.git
   cd parkinlots

   # 安裝 Python 依賴
   pip install requests beautifulsoup4

   # 啟動 Claude Code
   claude

   # 直接問：「台北市政府附近有停車位嗎？」
   ```

**優點：**
- ✅ 零額外工作，現在就能用
- ✅ 更新只需 `git pull`
- ✅ 適合團隊內部使用

**缺點：**
- ⚠️ 使用者需要 clone 整個專案

---

### 方式 2：打包成獨立 Archive（推薦給單獨分享）⭐⭐

**適合：** 獨立分發、不想讓人 clone 整個專案、GitHub Releases

**步驟：**

1. **執行打包腳本**
   ```bash
   cd .claude/skills/taipei-parking
   ./package.sh
   ```

2. **會產生：**
   ```
   dist/taipei-parking-skill-v1.0.0.zip  (12 KB)
   ```

3. **分享方式 A - GitHub Release：**
   ```bash
   # 上傳到 GitHub Releases
   gh release create v1.0.0 \
     dist/taipei-parking-skill-v1.0.0.zip \
     --title "Taipei Parking Skill v1.0.0" \
     --notes "First release of Taipei parking availability skill"
   ```

4. **分享方式 B - 直接傳檔案：**
   ```bash
   # Email、Slack、或任何方式傳送這個 12KB 檔案
   dist/taipei-parking-skill-v1.0.0.zip
   ```

**使用者安裝：**

```bash
# 下載 archive（如果是從 GitHub Release）
wget https://github.com/tzangms/parkinlots/releases/download/v1.0.0/taipei-parking-skill-v1.0.0.zip

# 解壓縮
unzip taipei-parking-skill-v1.0.0.zip
cd taipei-parking

# 執行安裝腳本（會自動判斷裝到專案或全域）
./install.sh

# 安裝 Python 依賴
pip install -r requirements.txt
```

**Archive 包含的檔案：**
```
taipei-parking/
├── SKILL.md              # Skill 定義
├── README.md             # 使用說明
├── reference.md          # 地點座標清單
├── requirements.txt      # Python 依賴
├── VERSION              # 版本號
├── install.sh           # 自動安裝腳本
└── scripts/
    └── find_parking.py  # 查詢腳本
```

**優點：**
- ✅ 獨立打包，不需要 clone 整個專案
- ✅ 自動安裝腳本
- ✅ 適合 GitHub Releases
- ✅ 包含版本管理

**缺點：**
- ⚠️ 使用者需要另外下載 `taipei_parking_api.py`（或你可以修改打包腳本包含它）

---

### 方式 3：發布為 Claude Code Plugin（最專業）⭐⭐⭐

**適合：** 公開發布到 marketplace、專業級分發、需要版本管理

**步驟：**

1. **建立 plugin 結構**
   ```bash
   mkdir -p taipei-parking-plugin/.claude-plugin
   mkdir -p taipei-parking-plugin/skills/taipei-parking
   ```

2. **複製 skill 檔案**
   ```bash
   cp -r .claude/skills/taipei-parking/* \
     taipei-parking-plugin/skills/taipei-parking/
   ```

3. **建立 plugin manifest**

   檔案：`taipei-parking-plugin/.claude-plugin/plugin.json`
   ```json
   {
     "name": "taipei-parking-skill",
     "description": "Real-time Taipei City parking availability API integration",
     "version": "1.0.0",
     "author": {
       "name": "tzangms",
       "email": "your-email@example.com"
     },
     "homepage": "https://github.com/tzangms/taipei-parking-plugin",
     "license": "MIT",
     "keywords": ["parking", "taipei", "taiwan", "real-time", "api"]
   }
   ```

4. **建立 marketplace（選用）**

   檔案：`taipei-parking-plugin/.claude-plugin/marketplace.json`
   ```json
   {
     "name": "taipei-parking-marketplace",
     "owner": {
       "name": "tzangms"
     },
     "plugins": [
       {
         "name": "taipei-parking-skill",
         "source": "./",
         "description": "Real-time Taipei City parking availability",
         "version": "1.0.0",
         "author": {
           "name": "tzangms"
         }
       }
     ]
   }
   ```

5. **上傳到 GitHub**
   ```bash
   cd taipei-parking-plugin
   git init
   git add .
   git commit -m "Initial commit: taipei-parking-skill plugin"
   git branch -M main
   git remote add origin https://github.com/tzangms/taipei-parking-plugin.git
   git push -u origin main
   ```

**使用者安裝：**
```bash
# 在 Claude Code 中執行
/plugin marketplace add tzangms/taipei-parking-plugin
/plugin install taipei-parking-skill@taipei-parking-marketplace
```

**優點：**
- ✅ 最專業的分發方式
- ✅ 版本管理內建
- ✅ 可以發布到官方 marketplace（如果有的話）
- ✅ 使用者安裝最簡單

**缺點：**
- ⚠️ 設定較複雜
- ⚠️ 需要額外維護 plugin repository

---

## 📋 快速決策指南

| 情況 | 推薦方式 |
|------|---------|
| 團隊內部使用 | **方式 1：Git Repository** |
| 發布給少數人 | **方式 2：Archive** |
| 公開發布 | **方式 2：Archive + GitHub Release** |
| 想要最專業 | **方式 3：Plugin** |
| 快速分享給朋友 | **方式 2：直接傳 zip** |

---

## 🔧 修改打包腳本包含 API Client

如果你想讓 archive 包含 `taipei_parking_api.py`，編輯 `package.sh`：

```bash
# 找到這一行：
if [ -f "../../taipei_parking_api.py" ]; then

# 改成你的實際路徑：
if [ -f "../../../taipei_parking_api.py" ]; then
```

或者手動複製：

```bash
cp /Users/tzangms/projects/parkinlots/taipei_parking_api.py \
   .claude/skills/taipei-parking/
```

然後重新執行 `./package.sh`

---

## 📝 版本更新流程

當你更新 skill 時：

1. **修改版本號**
   ```bash
   # 編輯 package.sh
   VERSION="1.1.0"  # 改這裡
   ```

2. **重新打包**
   ```bash
   ./package.sh
   ```

3. **發布新版本**
   ```bash
   gh release create v1.1.0 \
     dist/taipei-parking-skill-v1.1.0.zip \
     --title "Taipei Parking Skill v1.1.0" \
     --notes "What's new in this version..."
   ```

---

## 🎁 現成的分享檔案

你現在已經有：

```
.claude/skills/taipei-parking/
├── SKILL.md                           # ✅ Skill 定義
├── README.md                          # ✅ 完整使用說明
├── reference.md                       # ✅ 50+ 地點座標
├── DISTRIBUTION.md                    # ✅ 這份文件
├── package.sh                         # ✅ 打包腳本
├── scripts/find_parking.py           # ✅ 查詢腳本
└── dist/
    └── taipei-parking-skill-v1.0.0.zip  # ✅ 打包好的 archive (12 KB)
```

**立即可以：**
- 📤 上傳 `dist/taipei-parking-skill-v1.0.0.zip` 到 GitHub Release
- 📧 直接傳送 archive 給朋友
- 🔗 分享你的 git repository

---

## 🚀 建議的發布流程

### 如果你想公開分享：

1. **建立專屬 README**（在專案根目錄）
   ```markdown
   # Taipei Parking API Client

   ## Claude Code Skill

   This project includes a Claude Code skill for querying parking availability.

   See [.claude/skills/taipei-parking/README.md](.claude/skills/taipei-parking/README.md)
   ```

2. **上傳到 GitHub Release**
   ```bash
   gh release create v1.0.0 \
     .claude/skills/taipei-parking/dist/taipei-parking-skill-v1.0.0.zip \
     --title "Taipei Parking Skill v1.0.0" \
     --notes "First public release. Query real-time parking in Taipei City."
   ```

3. **在 README 中加入安裝說明**
   ```markdown
   ## Installation

   Download the latest release:
   https://github.com/tzangms/parkinlots/releases
   ```

---

## ❓ FAQ

**Q: Archive 包含 API client 嗎？**
A: 預設不包含（因為路徑找不到）。你可以手動複製 `taipei_parking_api.py` 到 skill 目錄後重新打包。

**Q: 使用者需要安裝什麼？**
A: Python 3.x 和 `requests`, `beautifulsoup4` 套件。Archive 中包含 `requirements.txt`。

**Q: Skill 能在 Windows 上使用嗎？**
A: 可以，只要有 Python 和 Claude Code。安裝腳本 `install.sh` 需要在 Git Bash 或 WSL 中執行。

**Q: 如何更新已安裝的 skill？**
A:
- Git 方式：`git pull`
- Archive 方式：重新執行 `install.sh`
- Plugin 方式：`/plugin update taipei-parking-skill`

---

## 📞 Support

如果使用者遇到問題，請他們：
1. 檢查 Python 版本：`python3 --version`（需要 3.7+）
2. 檢查依賴：`pip list | grep requests`
3. 測試 API：`python3 taipei_parking_api.py`
4. 查看 issues：https://github.com/tzangms/parkinlots/issues
