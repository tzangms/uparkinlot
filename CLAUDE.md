# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This project analyzes the Taipei City parking website (https://itaipeiparking.pma.gov.taipei/) to discover and document undocumented JSON APIs for real-time parking availability data.

## Development Commands

### Running the API Client
```bash
# Run the main API client (recommended for testing)
python3 taipei_parking_api.py

# Monitor network requests with Playwright
python3 inspect_api_details.py

# Basic network request monitoring
python3 check_parking_requests.py
```

### Installing Dependencies
```bash
pip install requests beautifulsoup4 playwright
```

## Code Architecture

### Core API Client (`taipei_parking_api.py`)

The main API client (`TaipeiParkingAPI` class) handles all interactions with Taipei parking APIs:

1. **CSRF Token Management**: The API requires a CSRF token for all requests. The client automatically:
   - Fetches the token from the website homepage on initialization
   - Tries multiple methods: `<input>` tag, `<meta>` tag, JavaScript variables, and cookies
   - Auto-retries with fresh token on 400 errors

2. **API Methods**:
   - `get_parking_lots(lon, lat, vehicle_type, parking_type)` - Get parking lots at coordinates
   - `get_regions()` - Get region/attraction data
   - `get_news()` - Get parking announcements (uses POST)
   - `find_nearby_parking(lon, lat, max_distance, vehicle_type)` - High-level helper that combines underground and street parking, filters available spots, and sorts by availability

3. **Key Implementation Details**:
   - All requests require headers: `x-csrf-token`, `referer`, `content-type: application/json`
   - Uses persistent `requests.Session()` for cookie management
   - Handles retries when CSRF token expires

### Playwright Monitoring Scripts

Two scripts monitor the website to discover API endpoints:

- **`inspect_api_details.py`**: Captures full request details (headers, POST body) for `/w1/` API calls. Saves individual JSON responses to files and provides detailed logging.

- **`check_parking_requests.py`**: Basic network listener that captures all JSON responses. Saves consolidated data to `parking_api_data.json`.

Both scripts hardcode output paths to `/Users/tzangms/projects/ytrss/` which should be updated if used elsewhere.

## API Documentation

### Main Parking API Endpoint

```
GET /w1/GetParks/{lon}/{lat}/{vehicle_type}/{parking_type}
```

**Parameters**:
- `vehicle_type`: `car`, `motor`, `bus`
- `parking_type`: `1` (underground/multi-level), `5` (street parking)

**Critical Response Fields**:
- `carRemainderNum` - Available spaces (core data point)
- `carTotalNum` - Total capacity
- `fullRateLevel` - Status: 1=green/充裕, 2=orange/尚可, 3=red/額滿
- `parkName`, `address`, `tel`, `payex` - Basic info
- Special spaces: `pregnancy_First`, `handicap_First`, `chargeStation`

**Note**: `-9` in any `RemainderNum` field means no data available for that vehicle type.

### Other Endpoints

- `GET /w1/GetRegion` - Returns `attractionsList`, `businessList`, `administrativeList`
- `POST /w1/GetNews` - Parking announcements with `title`, `content`, `creatTime`
- `GET /w1/UseRate/{days}` - Historical usage data

## Important Context

### CSRF Token Requirement

All API calls fail without proper CSRF token. When implementing new features:
1. Always use `TaipeiParkingAPI` class which handles token management
2. If making direct requests, ensure `_get_headers()` is called
3. Token is extracted from website homepage on first use

### Data Files

JSON files in the repo are snapshots from API responses:
- `api_1.json` - 47 underground parking lots
- `api_5.json` - 442 street parking spots
- `api_GetRegion.json` - Regions/attractions/districts
- `api_GetNews.json` - Announcements
- `parking_api_data.json` - Full network capture (676.7KB)
- `api_requests_details.json` - Request metadata with headers

These are reference data and should not be modified unless capturing fresh snapshots.

### Coordinate System

Uses WGS84 (lat/lon). Example reference point:
- Taipei City Hall: 121.56375, 25.03754
