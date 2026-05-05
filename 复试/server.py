#!/usr/bin/env python3
import http.server
import socketserver
import os
from pathlib import Path

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # 如果访问根路径，返回hehao.html
        if self.path == '/' or self.path == '':
            self.path = '/hehao.html'
        return super().do_GET()

# 改变到项目根目录
os.chdir(os.path.dirname(os.path.abspath(__file__)))

with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
    print(f"✓ 服务器已启动！")
    print(f"✓ 本地访问: http://localhost:{PORT}")
    print(f"✓ 按 Ctrl+C 停止服务器")
    print(f"\n现在你需要:")
    print(f"1. 安装内网穿透工具: pip install pyngrok")
    print(f"2. 或者使用在线工具: https://www.localtunnel.me")
    print(f"3. 或者使用: https://ngrok.com (需要注册)")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n✓ 服务器已停止")
