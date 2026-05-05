from PIL import Image, ImageDraw
import os

os.makedirs('src', exist_ok=True)

def draw_cc_cat_v2(filename, emotion):
    """绘制真实CC猫风格的表情包 - 根据提供的图片特征"""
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
    
    # 绘制眼睛
    eye_left_x = cx - 40
    eye_right_x = cx + 40
    eye_y = cy - 20
    
    if emotion == 1:  # 开心（闭眼，舌头）
        # 左眼闭眼弧线
        draw.arc([eye_left_x - 25, eye_y - 20, eye_left_x + 25, eye_y + 20], 0, 180, 
                fill=outline_color, width=6)
        # 右眼闭眼弧线
        draw.arc([eye_right_x - 25, eye_y - 20, eye_right_x + 25, eye_y + 20], 0, 180, 
                fill=outline_color, width=6)
    elif emotion == 2:  # 眩晕（螺旋眼）
        # 左眼螺旋
        for i in range(3):
            r = 15 - i * 5
            draw.arc([eye_left_x - r, eye_y - r, eye_left_x + r, eye_y + r], 0, 360, 
                    fill=outline_color, width=3)
        # 右眼螺旋
        for i in range(3):
            r = 15 - i * 5
            draw.arc([eye_right_x - r, eye_y - r, eye_right_x + r, eye_y + r], 0, 360, 
                    fill=outline_color, width=3)
    elif emotion == 3:  # 惊讶（睁眼，小点）
        # 左眼
        draw.ellipse([eye_left_x - 20, eye_y - 20, eye_left_x + 20, eye_y + 20], 
                    fill=(255, 255, 255), outline=outline_color, width=3)
        draw.ellipse([eye_left_x - 8, eye_y - 8, eye_left_x + 8, eye_y + 8], 
                    fill=outline_color)
        # 右眼
        draw.ellipse([eye_right_x - 20, eye_y - 20, eye_right_x + 20, eye_y + 20], 
                    fill=(255, 255, 255), outline=outline_color, width=3)
        draw.ellipse([eye_right_x - 8, eye_y - 8, eye_right_x + 8, eye_y + 8], 
                    fill=outline_color)
    elif emotion == 4:  # 开心大笑（闭眼，大笑）
        # 左眼闭眼弧线
        draw.arc([eye_left_x - 25, eye_y - 20, eye_left_x + 25, eye_y + 20], 0, 180, 
                fill=outline_color, width=6)
        # 右眼闭眼弧线
        draw.arc([eye_right_x - 25, eye_y - 20, eye_right_x + 25, eye_y + 20], 0, 180, 
                fill=outline_color, width=6)
    elif emotion == 5:  # 大哭（闭眼，大眼泪）
        # 左眼闭眼弧线
        draw.arc([eye_left_x - 25, eye_y - 20, eye_left_x + 25, eye_y + 20], 0, 180, 
                fill=outline_color, width=6)
        # 右眼闭眼弧线
        draw.arc([eye_right_x - 25, eye_y - 20, eye_right_x + 25, eye_y + 20], 0, 180, 
                fill=outline_color, width=6)
        # 大眼泪
        draw.ellipse([eye_left_x - 15, eye_y + 25, eye_left_x + 15, eye_y + 80], 
                    fill=(100, 180, 255), outline=(80, 160, 240), width=2)
        draw.ellipse([eye_right_x - 15, eye_y + 25, eye_right_x + 15, eye_y + 80], 
                    fill=(100, 180, 255), outline=(80, 160, 240), width=2)
        # 眼泪高光
        draw.ellipse([eye_left_x - 8, eye_y + 30, eye_left_x + 2, eye_y + 45], 
                    fill=(200, 230, 255))
        draw.ellipse([eye_right_x - 2, eye_y + 30, eye_right_x + 8, eye_y + 45], 
                    fill=(200, 230, 255))
    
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
    
    # 绘制嘴巴
    mouth_y = cy + 65
    if emotion == 1:  # 开心（舌头）
        draw.arc([cx - 40, mouth_y - 15, cx + 40, mouth_y + 35], 0, 180, 
                fill=outline_color, width=6)
        draw.ellipse([cx - 18, mouth_y + 30, cx + 18, mouth_y + 50], 
                    fill=pink_color, outline=outline_color, width=2)
    elif emotion == 2:  # 眩晕（微笑）
        draw.arc([cx - 35, mouth_y - 10, cx + 35, mouth_y + 25], 0, 180, 
                fill=outline_color, width=5)
    elif emotion == 3:  # 惊讶（小嘴）
        draw.ellipse([cx - 8, mouth_y - 5, cx + 8, mouth_y + 15], 
                    fill=outline_color, outline=outline_color, width=2)
    elif emotion == 4:  # 开心大笑（大笑）
        draw.arc([cx - 45, mouth_y - 20, cx + 45, mouth_y + 40], 0, 180, 
                fill=outline_color, width=7)
        # 牙齿
        for i in range(5):
            x = cx - 35 + i * 18
            draw.line([(x, mouth_y + 15), (x, mouth_y + 30)], fill=outline_color, width=2)
    elif emotion == 5:  # 大哭（哭脸）
        draw.arc([cx - 40, mouth_y, cx + 40, mouth_y + 50], 180, 360, 
                fill=outline_color, width=6)
    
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
    
    # 绘制肚子表情
    belly_mouth_y = body_y + 25
    if emotion == 1 or emotion == 4:  # 开心
        draw.line([(cx - 20, belly_mouth_y - 15), (cx + 20, belly_mouth_y - 15)], 
                 fill=outline_color, width=3)
        draw.arc([cx - 25, belly_mouth_y - 15, cx + 25, belly_mouth_y + 15], 0, 180, 
                fill=outline_color, width=3)
    else:  # 其他
        draw.line([(cx - 20, belly_mouth_y - 15), (cx + 20, belly_mouth_y - 15)], 
                 fill=outline_color, width=3)
        draw.arc([cx - 25, belly_mouth_y - 5, cx + 25, belly_mouth_y + 25], 180, 360, 
                fill=outline_color, width=3)
    
    img.save(filename)
    print(f"已生成: {filename}")

# 生成5张图片
draw_cc_cat_v2('src/1.png', 1)  # 开心笑脸
draw_cc_cat_v2('src/2.png', 2)  # 眩晕
draw_cc_cat_v2('src/3.png', 3)  # 惊讶
draw_cc_cat_v2('src/4.png', 4)  # 开心大笑
draw_cc_cat_v2('src/5.png', 5)  # 大哭

print("所有CC猫图片生成完成！")
