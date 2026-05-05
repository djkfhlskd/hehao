#!/usr/bin/env python3
import http.server
import socketserver
import os
import socket

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/' or self.path == '':
            self.path = '/hehao.html'
        return super().do_GET()

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def get_local_ip():
    """获取本机IP地址"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

local_ip = get_local_ip()

print(f"\n{'='*60}")
print(f"✓ 服务器已启动！")
print(f"{'='*60}")
print(f"\n📱 手机访问地址（同一网络）:")
print(f"   http://{local_ip}:{PORT}")
print(f"\n💻 本地访问地址:")
print(f"   http://localhost:{PORT}")
print(f"\n如需公网访问，请使用以下方案之一:")
print(f"1. 使用 Cloudflare Tunnel (推荐)")
print(f"   - 访问: https://dash.cloudflare.com/")
print(f"   - 安装: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/")
print(f"\n2. 使用 Frp 内网穿透")
print(f"3. 部署到云服务器 (阿里云、腾讯云等)")
print(f"\n按 Ctrl+C 停止服务")
print(f"{'='*60}\n")

try:
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        httpd.serve_forever()
except KeyboardInterrupt:
    print("\n✓ 服务器已停止")
