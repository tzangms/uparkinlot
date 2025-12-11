# 台北市停車場即時資訊 API 說明

## API 基本資訊

**Base URL:** `https://itaipeiparking.pma.gov.taipei`

**重要提醒:** 所有 API 請求都需要包含以下 headers：
```
x-csrf-token: [從首頁取得的 CSRF token]
referer: https://itaipeiparking.pma.gov.taipei/
content-type: application/json
```

## API 端點

### 1. 取得停車場資訊（含剩餘車位）

**端點:** `GET /w1/GetParks/{經度}/{緯度}/{車輛類型}/{停車場類型}`

**參數說明:**
- `經度` (lon): 經度座標 (例: 121.57428299999998)
- `緯度` (lat): 緯度座標 (例: 25.032209999999992)
- `車輛類型`:
  - `car` - 汽車
  - `motor` - 機車
  - `bus` - 大客車
- `停車場類型`:
  - `1` - 地下停車場/立體停車場
  - `5` - 路邊停車格

**範例請求:**
```
GET /w1/GetParks/121.57428299999998/25.032209999999992/car/1
```

**回應資料結構:**
```json
[
  {
    "parkId": "TPE0070",
    "parkName": "松壽廣場地下停車場",
    "servicetime": "24小時",
    "address": "松智路15號（地下共3層）",
    "tel": "0226550818",
    "payex": "小型車：計時 週一至週五30元/時...",
    "carTicketPrice": null,
    "lon": 121.56641,
    "lat": 25.03716,

    // 車位資訊
    "carTotalNum": 446,           // 總車位數
    "carRemainderNum": 37,        // 剩餘車位數
    "motorTotalNum": 0,           // 機車總數
    "motorRemainderNum": -9,      // 機車剩餘數（-9 表示無資料）
    "busTotalNum": 0,             // 大客車總數
    "busRemainderNum": -9,        // 大客車剩餘數
    "largeMotorTotalNum": 0,      // 大型重機總數
    "largeMotorRemainderNum": -9, // 大型重機剩餘數
    "bikeTotalNum": 0,            // 腳踏車位總數

    // 特殊車位
    "pregnancy_First": 8,              // 孕婦/育兒車位總數
    "pregnancy_FirstRemainderNum": 0,  // 孕婦/育兒車位剩餘數
    "handicap_First": 9,               // 身障車位總數
    "handicap_FirstRemainderNum": 2,   // 身障車位剩餘數
    "chargeStationTotalNum": 8,        // 充電樁總數
    "chargeStation": 2,                // 充電樁剩餘數

    // 其他資訊
    "fullRateLevel": 2,           // 滿位率等級 (1=綠色/充裕, 2=橘色/尚可, 3=紅色/額滿)
    "entrance": "[{\"Lon\":\"121.566401\",\"Lat\":\"25.037038\",\"Add\":\"松智路15巷\"}]",
    "industryId": null,
    "infoType": 1,                // 資訊類型
    "pointMapInfo": "[{\"TotalNum\":\"446\",\"RemainderNum\":\"37\",\"FullRateLevel\":\"2\"}]",
    "remark": null,
    "wkt": null,
    "dataType": "1",
    "cellShareTotalNum": 0,       // 共享車位總數
    "cellSegAvail": 0,            // 分時車位可用數
    "remarkBm": null,
    "publicPrivate": "本處委外停車場"  // 公營/委外/民營
  }
]
```

**實際測試結果:**
- 地下停車場 (type=1): 回傳 23 個停車場
- 路邊停車格 (type=5): 回傳 484 個停車格

---

### 2. 取得地區/景點資訊

**端點:** `GET /w1/GetRegion`

**回應資料結構:**
```json
{
  "attractionsList": [
    {
      "name": "故宮博物院",
      "Lon": 121.54886,
      "Lat": 25.10187
    },
    ...
  ],
  "businessList": [
    // 商圈資訊
  ],
  "administrativeList": [
    // 行政區資訊
  ]
}
```

---

### 3. 取得停車場公告

**端點:** `POST /w1/GetNews`

**回應資料結構:**
```json
[
  {
    "title": "南港區世貿公園地下停車場費率調整通知",
    "content": "為配合114年第4季南港展覽館展覽活動...",
    "url": "",
    "creatTime": "2025-09-23T14:33:36"
  }
]
```

---

### 4. 取得使用率資訊

**端點:** `GET /w1/UseRate/{天數}`

**參數說明:**
- `天數`: 查詢最近幾天的使用率 (例: 30)

**範例請求:**
```
GET /w1/UseRate/30
```

---

## 重要發現

### 1. CSRF Token 必須
所有 API 都需要從網站首頁取得 CSRF token 才能呼叫。Token 會放在 HTML 中或 cookie 中。

### 2. 剩餘車位欄位說明
- 正數：實際剩餘車位數
- `-9`：表示該類型車位無資料或不適用

### 3. 滿位率等級 (fullRateLevel)
- `1` (綠色): 車位充裕 (剩餘車位 > 30%)
- `2` (橘色): 車位尚可 (剩餘車位 10-30%)
- `3` (紅色): 車位額滿或即將額滿 (剩餘車位 < 10%)

### 4. 停車場類型
- `publicPrivate` 欄位:
  - "本處自營停車場"
  - "本處委外停車場"
  - "民營停車場"

### 5. 座標系統
使用 WGS84 座標系統 (經緯度)

---

## 實用範例

### 查詢台北市政府附近的停車場

```bash
# 地下停車場
GET /w1/GetParks/121.56375/25.03754/car/1

# 路邊停車格
GET /w1/GetParks/121.56375/25.03754/car/5
```

### 計算使用率

```python
usage_rate = ((carTotalNum - carRemainderNum) / carTotalNum) * 100
```

### 判斷是否有空位

```python
has_space = carRemainderNum > 0
```

---

## 資料更新頻率

根據觀察，停車場資訊應該是即時更新的，建議：
- 一般查詢：每 1-3 分鐘更新一次
- 導航使用：每 30 秒-1 分鐘更新一次
- 避免過度請求造成伺服器負擔

---

## 完整的 Python 範例

參考檔案：
- `check_parking_requests.py` - 使用 Playwright 監聽網絡請求
- `inspect_api_details.py` - 擷取 API 詳細資訊
- `api_1.json` - 地下停車場完整資料範例
- `api_5.json` - 路邊停車格完整資料範例
- `api_GetRegion.json` - 地區資訊完整資料
