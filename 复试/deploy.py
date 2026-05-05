import requests
import os
import json
from pathlib import Path

# Netlify Drop API (无需认证，直接上传)
NETLIFY_API = "https://api.netlify.com/api/v1/sites"

def deploy_to_netlify():
    """部署到Netlify"""
    
    # 准备文件
    files_to_upload = {}
    
    # 添加HTML文件
    with open('hehao.html', 'rb') as f:
        files_to_upload['hehao.html'] = f.read()
    
    # 添加图片文件
    src_dir = Path('src')
    for img_file in src_dir.glob('*.*'):
        if img_file.suffix.lower() in ['.png', '.jpg', '.jpeg']:
            with open(img_file, 'rb') as f:
                files_to_upload[f'src/{img_file.name}'] = f.read()
    
    print(f"准备上传 {len(files_to_upload)} 个文件...")
    
    # 创建部署
    try:
        # 使用Netlify的拖拽部署API
        response = requests.post(
            f"{NETLIFY_API}",
            files={k: (k, v) for k, v in files_to_upload.items()}
        )
        
        if response.status_code == 201:
            data = response.json()
            url = data.get('url')
            print(f"\n✓ 部署成功！")
            print(f"公网URL: {url}")
            print(f"完整URL: {url}/hehao.html")
            return url
        else:
            print(f"✗ 部署失败: {response.status_code}")
            print(response.text)
            return None
    except Exception as e:
        print(f"✗ 错误: {e}")
        return None

if __name__ == "__main__":
    deploy_to_netlify()
