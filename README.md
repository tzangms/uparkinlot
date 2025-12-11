# 台北停車場 API 分析專案

使用 Playwright 分析台北市停車場網站 (https://itaipeiparking.pma.gov.taipei/) 的 API 請求，成功找到停車剩餘車位的 JSON API。

## 📁 專案結構

```
taipei_parking_api_analysis/
├── README.md                       # 本說明檔案
│
├── 📄 文件
│   ├── 台北停車場API說明.md         # 完整的 API 技術文件
│   └── API摘要.md                   # 快速參考摘要
│
├── 🐍 Python 腳本
│   ├── taipei_parking_api.py       # ⭐ 主要 API 客戶端（推薦使用）
│   ├── inspect_api_details.py      # 詳細監聽 API 請求的 Playwright 腳本
│   ├── check_parking_requests.py   # 基本監聽網絡請求的 Playwright 腳本
│   └── test_parking_api.py         # 早期的 API 測試腳本（僅供參考）
│
└── 📊 JSON 資料檔案
    ├── api_1.json                  # 地下停車場資料（47 個）
    ├── api_5.json                  # 路邊停車格資料（442 個）
    ├── api_GetRegion.json          # 地區/景點資訊
    ├── api_GetNews.json            # 停車場公告
    ├── api_30.json                 # 使用率資料
    ├── parking_api_data.json       # 完整的網絡請求資料
    └── api_requests_details.json   # 請求詳細資訊（含 headers）
```

## 🚀 快速開始

### 安裝依賴

```bash
pip install requests beautifulsoup4 playwright
```

### 執行測試

```bash
# 執行主要 API 客戶端測試
python3 taipei_parking_api.py

# 或使用 Playwright 監聽網絡請求
python3 inspect_api_details.py
```

### Python 程式碼範例

```python
from taipei_parking_api import TaipeiParkingAPI

# 建立 API 客戶端
api = TaipeiParkingAPI()

# 查詢台北市政府附近的停車場
parking_lots = api.find_nearby_parking(
    lon=121.56375,
    lat=25.03754
)

# 顯示結果
for park in parking_lots[:5]:
    print(f"{park['parkName']}: {park['carRemainderNum']}/{park['carTotalNum']} 個空位")
```

## 🎯 核心 API 發現

### 停車場即時資訊 API

**端點:**
```
GET /w1/GetParks/{經度}/{緯度}/{車輛類型}/{停車場類型}
```

**參數說明:**
- `車輛類型`: car (汽車), motor (機車), bus (大客車)
- `停車場類型`: 1 (地下/立體停車場), 5 (路邊停車格)

**重要欄位:**
- `carRemainderNum` - 剩餘車位數 🎯
- `carTotalNum` - 總車位數
- `fullRateLevel` - 滿位率等級 (1=綠🟢, 2=橘🟡, 3=紅🔴)
- `payex` - 收費方式
- `address` - 地址
- `tel` - 電話

### 其他 API

1. **地區/景點資訊:** `GET /w1/GetRegion`
2. **停車場公告:** `POST /w1/GetNews`
3. **使用率資料:** `GET /w1/UseRate/{天數}`

## ⚠️ 重要注意事項

### CSRF Token 必須

所有 API 請求都需要包含以下 header：
```
x-csrf-token: [從首頁取得的 token]
referer: https://itaipeiparking.pma.gov.taipei/
content-type: application/json
```

`taipei_parking_api.py` 已經自動處理 CSRF token 的取得和使用。

## 📊 測試結果

在台北市政府附近 (121.56375, 25.03754) 的測試結果：

- ✅ 找到 44 個有空位的停車場
- ✅ 最多空位：臺北大巨蛋園區停車場 (904/1908 個車位)
- ✅ 包含地址、電話、收費方式等完整資訊
- ✅ 支援特殊車位查詢（孕婦車位、身障車位、充電樁）

## 🛠️ 工具說明

### taipei_parking_api.py （推薦）

完整的 API 客戶端，包含：
- 自動取得和管理 CSRF token
- 封裝所有 API 呼叫
- `find_nearby_parking()` - 搜尋附近有空位的停車場
- `get_parking_lots()` - 取得停車場列表
- `get_regions()` - 取得地區資訊
- `get_news()` - 取得公告

### inspect_api_details.py

使用 Playwright 監聽網站載入時的所有 API 請求：
- 擷取請求 headers 和 POST body
- 儲存回應 JSON 資料
- 顯示 API 請求詳情

### check_parking_requests.py

基本的 Playwright 網絡監聽腳本：
- 監聽所有網絡請求
- 過濾 JSON 格式的回應
- 搜尋停車相關的 URL

## 📝 資料檔案說明

### api_1.json
地下停車場/立體停車場完整資料（47 個停車場），包含：
- 停車場名稱、地址、電話
- 即時剩餘車位數
- 收費方式、營業時間
- 座標資訊

### api_5.json
路邊停車格完整資料（442 個停車格），包含：
- 停車格位置
- 收費時段
- 剩餘車位（大部分路邊停車格無即時資料）

### api_GetRegion.json
台北市地區/景點資訊，包含：
- 景點列表（attractionsList）
- 商圈列表（businessList）
- 行政區列表（administrativeList）

### parking_api_data.json
完整的網絡請求原始資料（676.7KB），包含所有 API 回應。

### api_requests_details.json
所有 API 請求的詳細資訊，包含 headers、method、URL 等。

## 📖 延伸閱讀

詳細的 API 說明請參閱：
- `台北停車場API說明.md` - 完整技術文件
- `API摘要.md` - 快速參考摘要

## 🔗 相關連結

- 台北停車場官網: https://itaipeiparking.pma.gov.taipei/
- Playwright 文件: https://playwright.dev/python/

## 📅 建立日期

2025-12-10

---

**結論:** 台北停車場網站提供完整的 JSON API，包含即時的停車剩餘車位資訊！
