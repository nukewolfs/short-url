#!/usr/bin/env python3
"""
短链生成工具
痛点：链接太长不方便分享，需要缩短
"""
import os
import sys
import requests

def shorten_url(long_url, custom_service=None):
    """生成短链"""
    print(f"🔗 缩短链接: {long_url}")
    
    # 免费短链API
    services = [
        ('tinyurl', 'https://tinyurl.com/api-create.php?url='),
        ('isgd', 'https://is.gd/create.php?format=simple&url='),
        ('cleanuri', 'https://cleanuri.com/api/v1/shorten'),
    ]
    
    for name, api_url in services:
        try:
            if '?' in api_url:
                # GET方式
                response = requests.get(api_url + long_url, timeout=10)
            else:
                # POST方式
                response = requests.post(api_url, data={'url': long_url}, timeout=10)
            
            if response.status_code == 200:
                short_url = response.text.strip()
                print(f"✅ 短链 ({name}): {short_url}")
                return short_url
        except Exception as e:
            print(f"⚠️ {name} 失败: {e}")
            continue
    
    print("❌ 所有短链服务都失败了")
    return None

def expand_url(short_url):
    """展开短链"""
    print(f"🔍 展开短链: {short_url}")
    
    try:
        response = requests.head(short_url, allow_redirects=True, timeout=10)
        long_url = response.url
        print(f"✅ 原始链接: {long_url}")
        return long_url
    except Exception as e:
        print(f"❌ 展开失败: {e}")
        return None

def batch_shorten(urls, output_file='shortened.txt'):
    """批量缩短"""
    print(f"📂 批量处理 {len(urls)} 个链接\n")
    
    results = []
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] 处理: {url[:50]}...")
        short = shorten_url(url)
        results.append(f"{url} -> {short}")
        print()
    
    # 保存
    with open(output_file, 'w') as f:
        f.write('\n'.join(results))
    
    print(f"✅ 结果保存到: {output_file}")
    return results

def main():
    print("="*50)
    print("🔗 短链生成器 v1.0")
    print("="*50)
    print("功能:")
    print("  1. 链接缩短")
    print("  2. 短链展开")
    print("  3. 批量处理\n")
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        
        if cmd == 'expand':
            expand_url(sys.argv[2] if len(sys.argv) > 2 else 'https://tinyurl.com/xxx')
        elif cmd == 'batch':
            urls = sys.argv[2:]
            if urls:
                batch_shorten(urls)
            else:
                print("请提供要处理的URL列表")
        else:
            shorten_url(cmd)
    else:
        print("用法:")
        print("  python short_url.py <长链接>")
        print("  python short_url.py expand <短链接>")
        print("  python short_url.py batch <url1> <url2> <url3>")

if __name__ == "__main__":
    main()
