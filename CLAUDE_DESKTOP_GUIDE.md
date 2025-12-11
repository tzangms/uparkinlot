# 在 Claude Desktop 中使用台北停車查詢

> ⚠️ **重要**: Claude Code Skills 只能在 Claude Code CLI 中使用，無法直接在 Claude Desktop 中使用。
> 本指南提供替代方案。

## 🎯 三種在 Claude Desktop 使用的方式

### 方式 1: 互動式腳本（最簡單）⭐⭐⭐

我已經建立了一個簡化的腳本 `query_parking_simple.py`，可以直接執行：

```bash
python3 /Users/tzangms/projects/parkinlots/query_parking_simple.py
```

**流程：**
1. 執行腳本會顯示常用地點選單
2. 選擇一個地點（輸入數字）
3. 自動查詢並顯示結果
4. 複製結果到 Claude Desktop 討論

**示範：**
```
🅿️ 台北停車場查詢工具

可用地點：
  1. 台北市政府
  2. 台北101
  3. 西門町
  4. 台北車站
  5. 士林夜市

請選擇地點 (1-5): 1

🔍 查詢 台北市政府 附近停車場...

✅ 找到 41 個停車場：

1. 府前廣場地下停車場
   車位: 209/1998
   地址: 松壽路1號(地下共2層)

2. 市府轉運站停車場
   車位: 208/473
   地址: 忠孝東路5段6號地下1至2、4至5層
...
```

---

### 方式 2: 在 Claude Desktop 中請求執行指令⭐⭐

在 Claude Desktop 對話框中輸入：

```
請幫我執行這個指令查詢台北 101 附近的停車場：

python3 /Users/tzangms/projects/parkinlots/.claude/skills/taipei-parking/scripts/find_parking.py \
  --lon 121.5645 \
  --lat 25.0340 \
  --distance 500 \
  --limit 10
```

然後：
1. 複製指令到終端機執行
2. 把輸出結果貼回 Claude Desktop
3. Claude 會幫你分析和總結結果

**優點：**
- ✅ 可以自訂參數
- ✅ 完整的功能

**缺點：**
- ⚠️ 需要手動複製貼上

---

### 方式 3: 在對話中提供 API 資訊⭐

直接在 Claude Desktop 中貼上這段：

```
我有一個台北停車場 API 客戶端，請幫我查詢資訊：

API 位置: /Users/tzangms/projects/parkinlots/taipei_parking_api.py

常用地點座標：
- 台北市政府: 121.56375, 25.03754
- 台北 101: 121.5645, 25.0340
- 西門町: 121.5068, 25.0420
- 台北車站: 121.5173, 25.0478

請給我建議如何查詢「[你要查的地點]」附近的停車場。
```

Claude Desktop 會：
- 讀取你的 API 程式碼
- 建議執行指令
- 幫你解釋如何使用

---

## 🔧 設定別名（選用）

在你的 `.zshrc` 或 `.bashrc` 加入：

```bash
# 台北停車查詢快捷指令
alias parking='python3 /Users/tzangms/projects/parkinlots/query_parking_simple.py'

# 或指定地點的快捷指令
parking-cityhall() {
  python3 /Users/tzangms/projects/parkinlots/.claude/skills/taipei-parking/scripts/find_parking.py \
    --lon 121.56375 --lat 25.03754 --distance 500 --limit 10
}

parking-101() {
  python3 /Users/tzangms/projects/parkinlots/.claude/skills/taipei-parking/scripts/find_parking.py \
    --lon 121.5645 --lat 25.0340 --distance 500 --limit 10
}
```

重新載入：
```bash
source ~/.zshrc  # 或 source ~/.bashrc
```

之後只需要執行：
```bash
parking              # 互動式選單
parking-cityhall     # 直接查詢市政府
parking-101          # 直接查詢 101
```

---

## 🎨 實際使用範例

### 場景：我要去西門町，想知道哪裡可以停車

**在 Claude Desktop 中：**

```
我：我要去西門町，幫我查附近的停車場

Claude：我可以幫你查詢。請在終端機執行以下指令：

python3 /Users/tzangms/projects/parkinlots/query_parking_simple.py

然後選擇「西門町」，或者直接執行：

python3 /Users/tzangms/projects/parkinlots/.claude/skills/taipei-parking/scripts/find_parking.py \
  --lon 121.5068 --lat 25.0420 --distance 800

執行後請把結果貼給我，我會幫你分析哪個停車場最適合。
```

**你執行指令，貼回結果：**

```
我：[貼上查詢結果]

🅿️ 找到 15 個停車場：

1. 西門町地下停車場
   車位: 45/200
   地址: 漢中街與成都路口

2. 峨嵋立體停車場
   車位: 12/150
   地址: 峨嵋街
...

Claude：根據查詢結果，我建議：

1. 西門町地下停車場 - 車位較多(45個)，離西門町最近
2. 如果西門町停車場滿了，峨嵋立體停車場是備案

建議路線：[提供詳細建議...]
```

---

## 📱 未來可能的整合方案

### 使用 MCP Server（進階）

如果你想要更深度整合到 Claude Desktop，可以考慮：

1. **建立 MCP Server**
   - 實作 Model Context Protocol
   - Claude Desktop 原生支援
   - 需要額外開發

2. **建立 Web API**
   - 架設簡單的 Flask/FastAPI server
   - Claude Desktop 可以呼叫 API
   - 需要 server 持續運行

這些方案較複雜，如果需要可以另外討論。

---

## 🔄 Claude Code vs Claude Desktop

| 功能 | Claude Code CLI | Claude Desktop |
|------|----------------|----------------|
| 自動載入 Skills | ✅ | ❌ |
| 執行本地腳本 | ✅ 直接執行 | ⚠️ 需手動 |
| 讀取專案檔案 | ✅ | ✅ |
| 程式碼分析 | ✅ | ✅ |
| 互動式工具 | ✅ Skills | ❌ 需替代方案 |

**建議：**
- 開發/工作：使用 **Claude Code CLI**（完整支援 skills）
- 日常對話：使用 **Claude Desktop** + 本指南的替代方案

---

## ✅ 總結

**在 Claude Desktop 使用停車查詢：**

1. **最簡單**: 執行 `query_parking_simple.py`，貼結果給 Claude
2. **最彈性**: 直接執行 `find_parking.py` 並貼結果
3. **最整合**: 設定 shell 別名，一鍵查詢

**在 Claude Code CLI 使用：**
```bash
cd /Users/tzangms/projects/parkinlots
claude

# 直接問：
"台北市政府附近有停車位嗎？"
# Skill 自動觸發，完全自動化
```

---

## 📞 需要幫助？

- Claude Code CLI 文檔: https://github.com/anthropics/claude-code
- MCP Server 開發: https://modelcontextprotocol.io/
- 這個專案的 Issues: https://github.com/tzangms/parkinlots/issues
