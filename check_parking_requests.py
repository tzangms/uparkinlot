#!/usr/bin/env python3
"""
監聽台北停車場網站的網絡請求，找出停車位資訊的 API
"""
import asyncio
import json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        # 啟動瀏覽器
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # 儲存所有 JSON 請求
        json_requests = []

        # 監聽所有網絡請求
        async def handle_request(request):
            print(f"📤 Request: {request.method} {request.url}")

        async def handle_response(response):
            url = response.url
            content_type = response.headers.get('content-type', '')

            # 只關注可能包含 JSON 資料的請求
            if 'json' in content_type or url.endswith('.json'):
                print(f"\n✅ JSON Response found!")
                print(f"   URL: {url}")
                print(f"   Status: {response.status}")
                print(f"   Content-Type: {content_type}")

                try:
                    # 嘗試獲取 JSON 內容
                    body = await response.json()
                    json_requests.append({
                        'url': url,
                        'status': response.status,
                        'data': body
                    })

                    # 打印部分資料結構
                    print(f"   Data preview: {json.dumps(body, ensure_ascii=False, indent=2)[:500]}...")

                except Exception as e:
                    print(f"   ⚠️ Could not parse as JSON: {e}")

            # 也檢查一些可能的 API 端點關鍵字
            keywords = ['parking', 'park', 'space', 'remain', 'available', 'api', 'data']
            if any(keyword in url.lower() for keyword in keywords):
                print(f"\n🔍 Potential parking-related URL:")
                print(f"   {url}")
                print(f"   Status: {response.status}")
                print(f"   Content-Type: {content_type}")

        page.on('request', handle_request)
        page.on('response', handle_response)

        print("🚗 正在訪問台北停車場網站...\n")

        # 訪問網站
        await page.goto('https://itaipeiparking.pma.gov.taipei/', wait_until='networkidle')

        # 等待額外的非同步請求
        print("\n⏳ 等待額外的網絡請求...\n")
        await asyncio.sleep(5)

        # 儲存完整的 JSON 資料
        if json_requests:
            output_file = '/Users/tzangms/projects/ytrss/parking_api_data.json'
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(json_requests, f, ensure_ascii=False, indent=2)
            print(f"\n💾 完整的 JSON 資料已儲存到: {output_file}")
            print(f"   共找到 {len(json_requests)} 個 JSON 請求")
        else:
            print("\n⚠️ 沒有找到 JSON 格式的請求")

        await browser.close()

if __name__ == '__main__':
    asyncio.run(main())
