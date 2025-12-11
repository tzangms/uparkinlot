# Taipei Parking API Reference

## Common Location Coordinates

Use these pre-mapped coordinates when users mention landmark names:

### Major Transportation Hubs
| Location | Chinese | Longitude | Latitude |
|----------|---------|-----------|----------|
| Taipei Main Station | 台北車站 | 121.5173 | 25.0478 |
| Taipei Bus Station | 台北轉運站 | 121.5173 | 25.0478 |
| Songshan Airport | 松山機場 | 121.5525 | 25.0639 |
| Nangang Station | 南港車站 | 121.6067 | 25.0525 |
| Banqiao Station | 板橋車站 | 121.4628 | 25.0140 |

### Government & Institutions
| Location | Chinese | Longitude | Latitude |
|----------|---------|-----------|----------|
| Taipei City Hall | 台北市政府 | 121.5638 | 25.0375 |
| Presidential Office | 總統府 | 121.5115 | 25.0404 |
| Chiang Kai-shek Memorial Hall | 中正紀念堂 | 121.5200 | 25.0359 |
| National Palace Museum | 故宮博物院 | 121.5485 | 25.1023 |
| Legislative Yuan | 立法院 | 121.5188 | 25.0438 |

### Shopping & Entertainment
| Location | Chinese | Longitude | Latitude |
|----------|---------|-----------|----------|
| Taipei 101 | 台北101 | 121.5645 | 25.0340 |
| Ximending | 西門町 | 121.5068 | 25.0420 |
| Shilin Night Market | 士林夜市 | 121.5242 | 25.0878 |
| Raohe Night Market | 饒河夜市 | 121.5773 | 25.0507 |
| Tonghua Night Market | 通化夜市 | 121.5533 | 25.0273 |
| Breeze Center | 微風廣場 | 121.5203 | 25.0476 |
| Shin Kong Mitsukoshi | 新光三越信義 | 121.5670 | 25.0360 |
| Eslite Dunnan | 誠品敦南 | 121.5487 | 25.0410 |
| Taipei Arena | 台北小巨蛋 | 121.5493 | 25.0510 |

### Cultural & Tourist Attractions
| Location | Chinese | Longitude | Latitude |
|----------|---------|-----------|----------|
| Longshan Temple | 龍山寺 | 121.4998 | 25.0366 |
| Xinyi District | 信義區 | 121.5670 | 25.0330 |
| Daan Forest Park | 大安森林公園 | 121.5353 | 25.0293 |
| Taipei Zoo | 台北動物園 | 121.5805 | 24.9987 |
| Maokong | 貓空 | 121.5775 | 24.9823 |
| Yangmingshan | 陽明山 | 121.5297 | 25.1558 |
| Beitou Hot Spring | 北投溫泉 | 121.5082 | 25.1372 |
| National Taiwan University | 台灣大學 | 121.5399 | 25.0173 |

### Business Districts
| Location | Chinese | Longitude | Latitude |
|----------|---------|-----------|----------|
| Xinyi Business District | 信義商圈 | 121.5670 | 25.0360 |
| Neihu Technology Park | 內湖科技園區 | 121.5780 | 25.0780 |
| Nangang Software Park | 南港軟體園區 | 121.6150 | 25.0590 |
| Zhongshan District | 中山區 | 121.5260 | 25.0630 |
| Daan District | 大安區 | 121.5433 | 25.0263 |

### Hospitals
| Location | Chinese | Longitude | Latitude |
|----------|---------|-----------|----------|
| National Taiwan University Hospital | 台大醫院 | 121.5173 | 25.0407 |
| Taipei Veterans General Hospital | 台北榮總 | 121.5188 | 25.1192 |
| Mackay Memorial Hospital | 馬偕醫院 | 121.5198 | 25.0623 |
| Cathay General Hospital | 國泰醫院 | 121.5430 | 25.0413 |

### Universities
| Location | Chinese | Longitude | Latitude |
|----------|---------|-----------|----------|
| National Taiwan University | 台灣大學 | 121.5399 | 25.0173 |
| National Taiwan Normal University | 師範大學 | 121.5278 | 25.0259 |
| National Chengchi University | 政治大學 | 121.5773 | 24.9887 |
| Taipei Medical University | 台北醫學大學 | 121.5648 | 25.0173 |

## API Response Fields

### Parking Lot Information
- `parkName` - Parking facility name (Chinese)
- `address` - Full address
- `tel` - Contact phone number
- `payex` - Payment methods accepted

### Availability Data
- `carRemainderNum` - Available car spaces (**-9 means no data**)
- `carTotalNum` - Total car capacity
- `motorRemainderNum` - Available motorcycle spaces
- `motorTotalNum` - Total motorcycle capacity
- `busRemainderNum` - Available bus spaces
- `busTotalNum` - Total bus capacity

### Status Indicators
- `fullRateLevel`:
  - `1` = 🟢 充裕 (Available) - plenty of space
  - `2` = 🟠 尚可 (Moderate) - some space left
  - `3` = 🔴 額滿 (Full) - no spaces available

### Special Parking Spaces
- `pregnancy_First` - Pregnancy priority spaces
- `handicap_First` - Handicapped parking spaces
- `chargeStation` - EV charging stations

### Location Data
- `longitude` / `lon` - WGS84 longitude
- `latitude` / `lat` - WGS84 latitude
- `serviceTime` - Operating hours

## Coordinate System Details

**Format**: WGS84 (World Geodetic System 1984)
- Same system used by Google Maps, GPS, etc.
- Longitude: East-West position (121.4 ~ 121.7 for Taipei)
- Latitude: North-South position (24.9 ~ 25.2 for Taipei)

**Example Coordinates**:
```
Taipei City Hall: 121.56375, 25.03754
Format: (longitude, latitude)
```

## Parking Types

| Type Code | Chinese | Description |
|-----------|---------|-------------|
| `1` | 路外停車場 | Underground/multi-level parking garages |
| `5` | 路邊停車格 | Street parking (metered spots) |

## Vehicle Types

| Code | Chinese | Description |
|------|---------|-------------|
| `car` | 汽車 | Passenger cars |
| `motor` | 機車 | Motorcycles/scooters |
| `bus` | 公車/遊覽車 | Buses |

## API Endpoints

Base URL: `https://itaipeiparking.pma.gov.taipei`

### Get Parking Lots
```
GET /w1/GetParks/{lon}/{lat}/{vehicle_type}/{parking_type}
```

**Headers Required**:
- `x-csrf-token`: CSRF token from homepage
- `referer`: https://itaipeiparking.pma.gov.taipei/
- `content-type`: application/json

### Get Regions
```
GET /w1/GetRegion
```
Returns: `attractionsList`, `businessList`, `administrativeList`

### Get News/Announcements
```
POST /w1/GetNews
```
Returns: `title`, `content`, `creatTime`

### Get Usage Rate
```
GET /w1/UseRate/{days}
```
Historical usage data for past N days.

## Troubleshooting

### No Data Available (-9)
When `carRemainderNum` = -9:
- Parking facility exists but doesn't track car availability
- Check other vehicle types (motorcycle/bus)
- Try nearby parking facilities

### CSRF Token Errors
The API client automatically handles CSRF tokens:
1. Fetches token from homepage on initialization
2. Retries with fresh token on 400 errors
3. Maintains session cookies

### Distance Calculation
Uses Haversine formula for great-circle distance:
- Accurate for distances up to ~10km
- Returns results in meters
- Earth radius: 6371 km

### Typical Search Distances
- **500m** - Walking distance (~6-7 min walk)
- **1000m** - Default, good balance
- **2000m** - Wider search for sparse areas
- **5000m** - District-level search

## Data Update Frequency

- Real-time availability updates every 3-5 minutes
- Facility information (address, phone, etc.) is static
- Best used for current availability, not historical trends

## Coverage Limitations

This API only covers:
- ✅ Taipei City (台北市)
- ❌ Not New Taipei City (新北市)
- ❌ Not other Taiwan cities

For locations outside Taipei City, coordinates will return empty results.
