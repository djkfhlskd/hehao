from PIL import Image, ImageDraw
import os

# 创建src文件夹
os.makedirs('src', exist_ok=True)

def draw_cat(filename, emotion):
    """绘制不同表情的CC猫"""
    # 创建图片
    img = Image.new('RGB', (200, 200), color='white')
    draw = ImageDraw.Draw(img)
    
    # 根据表情设置背景色
    if emotion == 1:  # 开心
        bg_color = (255, 230, 230)
    elif emotion == 6:  # 和好成功
        bg_color = (255, 204, 204)
    else:
        bg_color = (255, 230, 230)
    
    # 绘制背景圆形
    draw.ellipse([5, 5, 195, 195], fill=bg_color, outline=(255, 107, 157), width=2)
    
    # 绘制头部
    draw.ellipse([50, 35, 150, 135], fill=(255, 219, 172))
    
    # 绘制耳朵
    draw.polygon([(70, 35), (60, 10), (75, 30)], fill=(255, 219, 172))
    draw.polygon([(130, 35), (140, 10), (125, 30)], fill=(255, 219, 172))
    draw.polygon([(70, 35), (65, 20), (72, 32)], fill=(255, 179, 217))
    draw.polygon([(130, 35), (135, 20), (128, 32)], fill=(255, 179, 217))
    
    # 绘制眼睛
    if emotion == 6:  # 爱心眼
        # 左眼爱心
        draw.polygon([(75, 70), (80, 75), (85, 70), (80, 80)], fill=(255, 20, 147))
        # 右眼爱心
        draw.polygon([(115, 70), (120, 75), (125, 70), (120, 80)], fill=(255, 20, 147))
    else:
        # 普通眼睛
        draw.ellipse([72, 65, 88, 85], fill=(0, 0, 0))
        draw.ellipse([112, 65, 128, 85], fill=(0, 0, 0))
        draw.ellipse([76, 68, 82, 74], fill=(255, 255, 255))
        draw.ellipse([116, 68, 122, 74], fill=(255, 255, 255))
        
        # 绘制眼泪
        if emotion >= 2:
            draw.ellipse([76, 88, 84, 96], fill=(135, 206, 235))
            draw.ellipse([116, 88, 124, 96], fill=(135, 206, 235))
        if emotion >= 3:
            draw.ellipse([76, 96, 84, 104], fill=(135, 206, 235))
            draw.ellipse([116, 96, 124, 104], fill=(135, 206, 235))
        if emotion >= 4:
            draw.ellipse([74, 92, 86, 108], fill=(135, 206, 235))
            draw.ellipse([114, 92, 126, 108], fill=(135, 206, 235))
        if emotion >= 5:
            draw.ellipse([72, 92, 88, 112], fill=(135, 206, 235))
            draw.ellipse([112, 92, 128, 112], fill=(135, 206, 235))
    
    # 绘制鼻子
    draw.polygon([(100, 95), (95, 105), (105, 105)], fill=(255, 179, 217))
    
    # 绘制嘴巴
    if emotion == 1:  # 开心笑脸
        draw.arc([70, 100, 130, 130], 0, 180, fill=(0, 0, 0), width=2)
    elif emotion == 2:  # 委屈
        draw.arc([70, 105, 130, 125], 180, 360, fill=(0, 0, 0), width=2)
    elif emotion == 3:  # 哀求
        draw.arc([70, 100, 130, 130], 180, 360, fill=(0, 0, 0), width=2)
    elif emotion == 4:  # 大哭
        draw.arc([60, 105, 140, 135], 180, 360, fill=(0, 0, 0), width=2)
    elif emotion == 5:  # 非常伤心
        draw.arc([60, 110, 140, 140], 180, 360, fill=(0, 0, 0), width=3)
    elif emotion == 6:  # 开心爱心眼
        draw.arc([70, 100, 130, 130], 0, 180, fill=(0, 0, 0), width=2)
        # 绘制爱心装饰
        draw.polygon([(30, 40), (25, 35), (20, 40), (20, 45), (30, 55), (40, 45), (40, 40)], fill=(255, 20, 147))
        draw.polygon([(170, 40), (165, 35), (160, 40), (160, 45), (170, 55), (180, 45), (180, 40)], fill=(255, 20, 147))
    
    # 绘制腮红
    if emotion == 6:
        draw.ellipse([45, 80, 65, 100], fill=(255, 179, 217), outline=None)
        draw.ellipse([135, 80, 155, 100], fill=(255, 179, 217), outline=None)
    else:
        draw.ellipse([47, 82, 63, 98], fill=(255, 179, 217), outline=None)
        draw.ellipse([137, 82, 153, 98], fill=(255, 179, 217), outline=None)
    
    # 保存图片
    img.save(filename)
    print(f"已生成: {filename}")

# 生成6张图片
draw_cat('src/1.png', 1)  # 开心笑脸
draw_cat('src/2.png', 2)  # 委屈
draw_cat('src/3.png', 3)  # 哀求
draw_cat('src/4.png', 4)  # 大哭
draw_cat('src/5.png', 5)  # 非常伤心
draw_cat('src/6.png', 6)  # 开心爱心眼（和好成功）

print("所有图片生成完成！")
