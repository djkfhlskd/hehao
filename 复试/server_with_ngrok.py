#!/usr/bin/env python3
import http.server
import socketserver
import os
import threading
from pyngrok import ngrok

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # 如果访问根路径，返回hehao.html
        if self.path == '/' or self.path == '':
            self.path = '/hehao.html'
        return super().do_GET()

# 改变到项目根目录
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def start_server():
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"✓ 本地服务器已启动: http://localhost:{PORT}")
        httpd.serve_forever()

# 启动服务器线程
server_thread = threading.Thread(target=start_server, daemon=True)
server_thread.start()

# 启动ngrok
try:
    print("✓ 正在生成公网URL...")
    public_url = ngrok.connect(PORT, "http")
    print(f"\n{'='*50}")
    print(f"✓ 公网URL已生成！")
    print(f"{'='*50}")
    print(f"\n📱 手机访问地址:")
    print(f"{public_url}")
    print(f"\n💻 本地访问地址:")
    print(f"http://localhost:{PORT}")
    print(f"\n按 Ctrl+C 停止服务")
    print(f"{'='*50}\n")
    
    # 保持运行
    ngrok_process = ngrok.get_ngrok_process()
    ngrok_process.proc.wait()
except Exception as e:
    print(f"✗ 错误: {e}")
    print(f"请确保网络连接正常")
