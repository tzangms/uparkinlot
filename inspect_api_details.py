#!/usr/bin/env python3
"""
詳細監聽台北停車場網站的 API 請求，包括 headers 和 request body
"""
import asyncio
import json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # 儲存 API 請求詳情
        api_requests = []

        async def handle_request(request):
            # 只關注 /w1/ API 請求
            if '/w1/' in request.url:
                request_info = {
                    'url': request.url,
                    'method': request.method,
                    'headers': dict(request.headers),
                    'post_data': None
                }

                # 獲取 POST 資料
                if request.method == 'POST':
                    try:
                        post_data = request.post_data
                        request_info['post_data'] = post_data
                    except Exception as e:
                        request_info['post_data_error'] = str(e)

                api_requests.append(request_info)

                print(f"\n{'='*80}")
                print(f"📤 {request.method} {request.url}")
                print(f"{'='*80}")
                print(f"Headers:")
                for key, value in request.headers.items():
                    if key.lower() not in ['cookie', 'authorization']:  # 隱藏敏感資訊
                        print(f"  {key}: {value}")
                if request.method == 'POST' and request_info['post_data']:
                    print(f"\nPOST Data:")
                    print(f"  {request_info['post_data']}")

        async def handle_response(response):
            # 只關注 /w1/ API 回應
            if '/w1/' in response.url:
                content_type = response.headers.get('content-type', '')

                print(f"\n✅ Response: {response.status}")
                print(f"   Content-Type: {content_type}")

                if 'json' in content_type:
                    try:
                        body = await response.json()

                        # 儲存到檔案
                        filename = response.url.split('/')[-1].split('?')[0]
                        output_file = f'/Users/tzangms/projects/ytrss/api_{filename}.json'

                        with open(output_file, 'w', encoding='utf-8') as f:
                            json.dump(body, f, ensure_ascii=False, indent=2)

                        print(f"   💾 已儲存到: {output_file}")

                        # 如果是停車場資料，顯示前幾筆
                        if 'GetParks' in response.url and isinstance(body, list) and len(body) > 0:
                            print(f"   📊 共 {len(body)} 個停車場")
                            print(f"\n   範例資料（第 1 筆）:")
                            first = body[0]
                            print(f"     停車場: {first.get('parkName')}")
                            print(f"     剩餘車位: {first.get('carRemainderNum')}/{first.get('carTotalNum')}")

                    except Exception as e:
                        print(f"   ⚠️ JSON 解析錯誤: {e}")

        page.on('request', handle_request)
        page.on('response', handle_response)

        print("🚗 正在訪問台北停車場網站...\n")

        # 訪問網站
        await page.goto('https://itaipeiparking.pma.gov.taipei/', wait_until='networkidle')

        # 等待所有 API 請求完成
        print("\n⏳ 等待所有 API 請求完成...\n")
        await asyncio.sleep(8)

        # 儲存所有 API 請求詳情
        output_file = '/Users/tzangms/projects/ytrss/api_requests_details.json'
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(api_requests, f, ensure_ascii=False, indent=2)

        print(f"\n{'='*80}")
        print(f"✅ 完成！共擷取 {len(api_requests)} 個 API 請求")
        print(f"💾 詳細資訊已儲存到: {output_file}")
        print(f"{'='*80}\n")

        # 顯示摘要
        print("API 請求摘要:")
        for req in api_requests:
            print(f"  {req['method']} {req['url']}")
            if req['post_data']:
                print(f"     → POST Data: {req['post_data'][:100]}...")

        await browser.close()

if __name__ == '__main__':
    asyncio.run(main())
