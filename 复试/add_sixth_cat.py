from PIL import Image, ImageDraw
import os

def draw_cc_cat_happy_heart(filename):
    """绘制开心爱心眼的CC猫（和好成功）"""
    size = 400
    img = Image.new('RGB', (size, size), color=(240, 240, 240))
    draw = ImageDraw.Draw(img, 'RGBA')
    
    # 颜色定义
    cat_color = (255, 250, 205)  # 浅黄色
    outline_color = (139, 90, 43)  # 棕色
    pink_color = (255, 200, 220)  # 粉红色
    gray_color = (200, 200, 200)  # 灰色
    
    cx, cy = size // 2, size // 2 - 30
    
    # 绘制头部
    head_r = 100
    draw.ellipse([cx - head_r, cy - head_r, cx + head_r, cy + head_r], 
                fill=cat_color, outline=outline_color, width=5)
    
    # 绘制耳朵
    ear_left_points = [(cx - 70, cy - 80), (cx - 100, cy - 140), (cx - 40, cy - 90)]
    draw.polygon(ear_left_points, fill=cat_color, outline=outline_color)
    draw.line(ear_left_points + [ear_left_points[0]], fill=outline_color, width=5)
    
    ear_right_points = [(cx + 70, cy - 80), (cx + 100, cy - 140), (cx + 40, cy - 90)]
    draw.polygon(ear_right_points, fill=cat_color, outline=outline_color)
    draw.line(ear_right_points + [ear_right_points[0]], fill=outline_color, width=5)
    
    # 耳朵内部
    draw.ellipse([cx - 75, cy - 95, cx - 55, cy - 70], fill=gray_color, outline=outline_color, width=2)
    draw.ellipse([cx + 55, cy - 95, cx + 75, cy - 70], fill=gray_color, outline=outline_color, width=2)
    
    # 绘制眼睛 - 爱心眼
    eye_left_x = cx - 40
    eye_right_x = cx + 40
    eye_y = cy - 20
    
    # 左眼爱心
    draw.polygon([(eye_left_x - 20, eye_y - 15), (eye_left_x, eye_y - 30), (eye_left_x + 20, eye_y - 15), 
                 (eye_left_x, eye_y + 15)], 
                fill=(255, 20, 147), outline=outline_color)
    draw.line([(eye_left_x - 20, eye_y - 15), (eye_left_x, eye_y - 30), (eye_left_x + 20, eye_y - 15), 
              (eye_left_x, eye_y + 15), (eye_left_x - 20, eye_y - 15)], 
             fill=outline_color, width=4)
    
    # 右眼爱心
    draw.polygon([(eye_right_x - 20, eye_y - 15), (eye_right_x, eye_y - 30), (eye_right_x + 20, eye_y - 15), 
                 (eye_right_x, eye_y + 15)], 
                fill=(255, 20, 147), outline=outline_color)
    draw.line([(eye_right_x - 20, eye_y - 15), (eye_right_x, eye_y - 30), (eye_right_x + 20, eye_y - 15), 
              (eye_right_x, eye_y + 15), (eye_right_x - 20, eye_y - 15)], 
             fill=outline_color, width=4)
    
    # 绘制胡须
    whisker_y = cy + 15
    whisker_len = 100
    # 左胡须
    draw.line([(cx - head_r, whisker_y - 15), (cx - head_r - whisker_len, whisker_y - 20)], 
             fill=outline_color, width=5)
    draw.line([(cx - head_r, whisker_y), (cx - head_r - whisker_len, whisker_y)], 
             fill=outline_color, width=5)
    draw.line([(cx - head_r, whisker_y + 15), (cx - head_r - whisker_len, whisker_y + 20)], 
             fill=outline_color, width=5)
    # 右胡须
    draw.line([(cx + head_r, whisker_y - 15), (cx + head_r + whisker_len, whisker_y - 20)], 
             fill=outline_color, width=5)
    draw.line([(cx + head_r, whisker_y), (cx + head_r + whisker_len, whisker_y)], 
             fill=outline_color, width=5)
    draw.line([(cx + head_r, whisker_y + 15), (cx + head_r + whisker_len, whisker_y + 20)], 
             fill=outline_color, width=5)
    
    # 绘制鼻子
    nose_y = cy + 40
    draw.polygon([(cx, nose_y), (cx - 15, nose_y + 20), (cx + 15, nose_y + 20)], 
                fill=pink_color, outline=outline_color, width=2)
    
    # 绘制嘴巴 - 开心大笑
    mouth_y = cy + 65
    draw.arc([cx - 45, mouth_y - 20, cx + 45, mouth_y + 40], 0, 180, 
            fill=outline_color, width=7)
    # 牙齿
    for i in range(5):
        x = cx - 35 + i * 18
        draw.line([(x, mouth_y + 15), (x, mouth_y + 30)], fill=outline_color, width=2)
    
    # 绘制腮红
    draw.ellipse([cx - 120, cy + 20, cx - 70, cy + 70], 
                fill=pink_color, outline=None)
    draw.ellipse([cx + 70, cy + 20, cx + 120, cy + 70], 
                fill=pink_color, outline=None)
    
    # 绘制身体
    body_y = cy + 130
    body_r = 80
    draw.ellipse([cx - body_r, body_y - body_r, cx + body_r, body_y + body_r],
                fill=cat_color, outline=outline_color, width=5)
    
    # 绘制前腿
    leg_y = body_y + body_r - 30
    draw.ellipse([cx - 60, leg_y, cx - 25, leg_y + 70],
                fill=cat_color, outline=outline_color, width=5)
    draw.ellipse([cx + 25, leg_y, cx + 60, leg_y + 70],
                fill=cat_color, outline=outline_color, width=5)
    
    # 绘制肚子圆圈
    belly_r = 50
    draw.ellipse([cx - belly_r, body_y - belly_r + 15, cx + belly_r, body_y + belly_r - 15],
                fill=(255, 255, 255), outline=(200, 200, 200), width=3)
    
    # 绘制肚子表情 - 开心
    belly_mouth_y = body_y + 25
    draw.line([(cx - 20, belly_mouth_y - 15), (cx + 20, belly_mouth_y - 15)], 
             fill=outline_color, width=3)
    draw.arc([cx - 25, belly_mouth_y - 15, cx + 25, belly_mouth_y + 15], 0, 180, 
            fill=outline_color, width=3)
    
    img.save(filename)
    print(f"已生成: {filename}")

# 生成第6张图片
draw_cc_cat_happy_heart('src/6.png')
print("第6张CC猫图片生成完成！")
