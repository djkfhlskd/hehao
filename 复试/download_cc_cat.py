from PIL import Image, ImageDraw
import os

os.makedirs('src', exist_ok=True)

def draw_detailed_cc_cat(filename, emotion):
    """绘制高质量的CC猫风格图片，完全复现参考图"""
    # 创建更大的画布以获得更好的质量
    size = 400
    img = Image.new('RGB', (size, size), color=(230, 230, 230))
    draw = ImageDraw.Draw(img, 'RGBA')
    
    # 颜色定义
    cat_color = (255, 250, 200)  # 浅黄色
    outline_color = (120, 80, 40)  # 深棕色
    pink_color = (255, 180, 200)  # 粉红色
    
    # 绘制头部（大圆形）
    head_center_x, head_center_y = size // 2, size // 2 - 20
    head_radius = 90
    
    # 头部主体
    draw.ellipse(
        [head_center_x - head_radius, head_center_y - head_radius,
         head_center_x + head_radius, head_center_y + head_radius],
        fill=cat_color, outline=outline_color, width=4
    )
    
    # 绘制耳朵（三角形）
    ear_left_x = head_center_x - 60
    ear_right_x = head_center_x + 60
    ear_top_y = head_center_y - 100
    
    # 左耳
    draw.polygon(
        [(ear_left_x, head_center_y - 50), (ear_left_x - 40, ear_top_y), (ear_left_x + 30, head_center_y - 40)],
        fill=cat_color, outline=outline_color
    )
    draw.line([(ear_left_x, head_center_y - 50), (ear_left_x - 40, ear_top_y), (ear_left_x + 30, head_center_y - 40), (ear_left_x, head_center_y - 50)], 
              fill=outline_color, width=4)
    
    # 右耳
    draw.polygon(
        [(ear_right_x, head_center_y - 50), (ear_right_x + 40, ear_top_y), (ear_right_x - 30, head_center_y - 40)],
        fill=cat_color, outline=outline_color
    )
    draw.line([(ear_right_x, head_center_y - 50), (ear_right_x + 40, ear_top_y), (ear_right_x - 30, head_center_y - 40), (ear_right_x, head_center_y - 50)], 
              fill=outline_color, width=4)
    
    # 耳朵内部（灰色）
    draw.ellipse([ear_left_x - 15, head_center_y - 60, ear_left_x + 15, head_center_y - 30], 
                 fill=(200, 200, 200), outline=outline_color, width=2)
    draw.ellipse([ear_right_x - 15, head_center_y - 60, ear_right_x + 15, head_center_y - 30], 
                 fill=(200, 200, 200), outline=outline_color, width=2)
    
    # 绘制眼睛
    eye_left_x = head_center_x - 35
    eye_right_x = head_center_x + 35
    eye_y = head_center_y - 15
    
    if emotion == 1:  # 开心（闭眼）
        # 左眼闭眼
        draw.arc([eye_left_x - 20, eye_y - 15, eye_left_x + 20, eye_y + 15], 0, 180, 
                fill=outline_color, width=5)
        # 右眼闭眼
        draw.arc([eye_right_x - 20, eye_y - 15, eye_right_x + 20, eye_y + 15], 0, 180, 
                fill=outline_color, width=5)
    elif emotion == 2:  # 委屈（睁眼，小眼泪）
        # 左眼
        draw.ellipse([eye_left_x - 18, eye_y - 18, eye_left_x + 18, eye_y + 18], 
                    fill=(255, 255, 255), outline=outline_color, width=3)
        draw.ellipse([eye_left_x - 8, eye_y - 5, eye_left_x + 8, eye_y + 10], 
                    fill=outline_color)
        # 右眼
        draw.ellipse([eye_right_x - 18, eye_y - 18, eye_right_x + 18, eye_y + 18], 
                    fill=(255, 255, 255), outline=outline_color, width=3)
        draw.ellipse([eye_right_x - 8, eye_y - 5, eye_right_x + 8, eye_y + 10], 
                    fill=outline_color)
        # 眼泪
        draw.ellipse([eye_left_x - 5, eye_y + 20, eye_left_x + 5, eye_y + 35], 
                    fill=(135, 206, 235), outline=(100, 180, 220), width=1)
        draw.ellipse([eye_right_x - 5, eye_y + 20, eye_right_x + 5, eye_y + 35], 
                    fill=(135, 206, 235), outline=(100, 180, 220), width=1)
    elif emotion == 3:  # 哀求（睁眼，大眼泪）
        # 左眼
        draw.ellipse([eye_left_x - 18, eye_y - 18, eye_left_x + 18, eye_y + 18], 
                    fill=(255, 255, 255), outline=outline_color, width=3)
        draw.ellipse([eye_left_x - 8, eye_y - 5, eye_left_x + 8, eye_y + 10], 
                    fill=outline_color)
        # 右眼
        draw.ellipse([eye_right_x - 18, eye_y - 18, eye_right_x + 18, eye_y + 18], 
                    fill=(255, 255, 255), outline=outline_color, width=3)
        draw.ellipse([eye_right_x - 8, eye_y - 5, eye_right_x + 8, eye_y + 10], 
                    fill=outline_color)
        # 大眼泪
        draw.ellipse([eye_left_x - 8, eye_y + 20, eye_left_x + 8, eye_y + 50], 
                    fill=(135, 206, 235), outline=(100, 180, 220), width=2)
        draw.ellipse([eye_right_x - 8, eye_y + 20, eye_right_x + 8, eye_y + 50], 
                    fill=(135, 206, 235), outline=(100, 180, 220), width=2)
    elif emotion == 4:  # 大哭（睁眼，很多眼泪）
        # 左眼
        draw.ellipse([eye_left_x - 18, eye_y - 18, eye_left_x + 18, eye_y + 18], 
                    fill=(255, 255, 255), outline=outline_color, width=3)
        draw.ellipse([eye_left_x - 8, eye_y - 5, eye_left_x + 8, eye_y + 10], 
                    fill=outline_color)
        # 右眼
        draw.ellipse([eye_right_x - 18, eye_y - 18, eye_right_x + 18, eye_y + 18], 
                    fill=(255, 255, 255), outline=outline_color, width=3)
        draw.ellipse([eye_right_x - 8, eye_y - 5, eye_right_x + 8, eye_y + 10], 
                    fill=outline_color)
        # 多个眼泪
        draw.ellipse([eye_left_x - 8, eye_y + 20, eye_left_x + 8, eye_y + 50], 
                    fill=(135, 206, 235), outline=(100, 180, 220), width=2)
        draw.ellipse([eye_left_x - 8, eye_y + 50, eye_left_x + 8, eye_y + 80], 
                    fill=(135, 206, 235), outline=(100, 180, 220), width=2)
        draw.ellipse([eye_right_x - 8, eye_y + 20, eye_right_x + 8, eye_y + 50], 
                    fill=(135, 206, 235), outline=(100, 180, 220), width=2)
        draw.ellipse([eye_right_x - 8, eye_y + 50, eye_right_x + 8, eye_y + 80], 
                    fill=(135, 206, 235), outline=(100, 180, 220), width=2)
    elif emotion == 5:  # 非常伤心（闭眼，眼泪）
        # 左眼闭眼
        draw.arc([eye_left_x - 20, eye_y - 15, eye_left_x + 20, eye_y + 15], 0, 180, 
                fill=outline_color, width=5)
        # 右眼闭眼
        draw.arc([eye_right_x - 20, eye_y - 15, eye_right_x + 20, eye_y + 15], 0, 180, 
                fill=outline_color, width=5)
        # 眼泪
        draw.ellipse([eye_left_x - 8, eye_y + 20, eye_left_x + 8, eye_y + 60], 
                    fill=(135, 206, 235), outline=(100, 180, 220), width=2)
        draw.ellipse([eye_right_x - 8, eye_y + 20, eye_right_x + 8, eye_y + 60], 
                    fill=(135, 206, 235), outline=(100, 180, 220), width=2)
    elif emotion == 6:  # 开心爱心眼（和好成功）
        # 左眼爱心
        draw.polygon([(eye_left_x - 15, eye_y - 15), (eye_left_x, eye_y - 25), (eye_left_x + 15, eye_y - 15), 
                     (eye_left_x, eye_y + 10)], 
                    fill=(255, 20, 147), outline=outline_color)
        draw.line([(eye_left_x - 15, eye_y - 15), (eye_left_x, eye_y - 25), (eye_left_x + 15, eye_y - 15), 
                  (eye_left_x, eye_y + 10), (eye_left_x - 15, eye_y - 15)], 
                 fill=outline_color, width=3)
        # 右眼爱心
        draw.polygon([(eye_right_x - 15, eye_y - 15), (eye_right_x, eye_y - 25), (eye_right_x + 15, eye_y - 15), 
                     (eye_right_x, eye_y + 10)], 
                    fill=(255, 20, 147), outline=outline_color)
        draw.line([(eye_right_x - 15, eye_y - 15), (eye_right_x, eye_y - 25), (eye_right_x + 15, eye_y - 15), 
                  (eye_right_x, eye_y + 10), (eye_right_x - 15, eye_y - 15)], 
                 fill=outline_color, width=3)
    
    # 绘制胡须
    whisker_y = head_center_y + 10
    whisker_length = 80
    # 左胡须
    draw.line([(head_center_x - head_radius, whisker_y - 10), (head_center_x - head_radius - whisker_length, whisker_y - 15)], 
             fill=outline_color, width=4)
    draw.line([(head_center_x - head_radius, whisker_y), (head_center_x - head_radius - whisker_length, whisker_y)], 
             fill=outline_color, width=4)
    draw.line([(head_center_x - head_radius, whisker_y + 10), (head_center_x - head_radius - whisker_length, whisker_y + 15)], 
             fill=outline_color, width=4)
    # 右胡须
    draw.line([(head_center_x + head_radius, whisker_y - 10), (head_center_x + head_radius + whisker_length, whisker_y - 15)], 
             fill=outline_color, width=4)
    draw.line([(head_center_x + head_radius, whisker_y), (head_center_x + head_radius + whisker_length, whisker_y)], 
             fill=outline_color, width=4)
    draw.line([(head_center_x + head_radius, whisker_y + 10), (head_center_x + head_radius + whisker_length, whisker_y + 15)], 
             fill=outline_color, width=4)
    
    # 绘制鼻子
    nose_y = head_center_y + 30
    draw.polygon([(head_center_x, nose_y), (head_center_x - 12, nose_y + 15), (head_center_x + 12, nose_y + 15)], 
                fill=pink_color, outline=outline_color, width=2)
    
    # 绘制嘴巴
    mouth_y = head_center_y + 50
    if emotion == 1 or emotion == 6:  # 开心
        # 嘴巴弧线
        draw.arc([head_center_x - 35, mouth_y - 10, head_center_x + 35, mouth_y + 30], 0, 180, 
                fill=outline_color, width=5)
        # 舌头
        draw.ellipse([head_center_x - 15, mouth_y + 25, head_center_x + 15, mouth_y + 45], 
                    fill=pink_color, outline=outline_color, width=2)
    elif emotion == 2:  # 委屈
        draw.line([(head_center_x - 30, mouth_y), (head_center_x + 30, mouth_y)], 
                 fill=outline_color, width=4)
    elif emotion == 3 or emotion == 4 or emotion == 5:  # 哭泣
        draw.arc([head_center_x - 35, mouth_y, head_center_x + 35, mouth_y + 40], 180, 360, 
                fill=outline_color, width=5)
    
    # 绘制腮红
    draw.ellipse([head_center_x - 100, head_center_y + 20, head_center_x - 60, head_center_y + 60], 
                fill=pink_color, outline=None)
    draw.ellipse([head_center_x + 60, head_center_y + 20, head_center_x + 100, head_center_y + 60], 
                fill=pink_color, outline=None)
    
    # 绘制身体
    body_y = head_center_y + 100
    body_radius = 70
    draw.ellipse([head_center_x - body_radius, body_y - body_radius, 
                 head_center_x + body_radius, body_y + body_radius],
                fill=cat_color, outline=outline_color, width=4)
    
    # 绘制前腿
    leg_y = body_y + body_radius - 20
    draw.ellipse([head_center_x - 50, leg_y, head_center_x - 20, leg_y + 60],
                fill=cat_color, outline=outline_color, width=4)
    draw.ellipse([head_center_x + 20, leg_y, head_center_x + 50, leg_y + 60],
                fill=cat_color, outline=outline_color, width=4)
    
    # 绘制肚子圆圈
    belly_radius = 45
    draw.ellipse([head_center_x - belly_radius, body_y - belly_radius + 10, 
                 head_center_x + belly_radius, body_y + belly_radius - 10],
                fill=(255, 255, 255), outline=(200, 200, 200), width=3)
    
    # 绘制肚子表情（根据情绪）
    belly_mouth_y = body_y + 20
    if emotion == 1 or emotion == 6:  # 开心
        draw.line([(head_center_x - 15, belly_mouth_y - 10), (head_center_x + 15, belly_mouth_y - 10)], 
                 fill=outline_color, width=3)
        draw.arc([head_center_x - 20, belly_mouth_y - 10, head_center_x + 20, belly_mouth_y + 15], 0, 180, 
                fill=outline_color, width=3)
    else:  # 伤心
        draw.line([(head_center_x - 15, belly_mouth_y - 10), (head_center_x + 15, belly_mouth_y - 10)], 
                 fill=outline_color, width=3)
        draw.arc([head_center_x - 20, belly_mouth_y - 5, head_center_x + 20, belly_mouth_y + 20], 180, 360, 
                fill=outline_color, width=3)
    
    # 保存图片
    img.save(filename)
    print(f"已生成: {filename}")

# 生成6张图片
draw_detailed_cc_cat('src/1.png', 1)  # 开心笑脸
draw_detailed_cc_cat('src/2.png', 2)  # 委屈
draw_detailed_cc_cat('src/3.png', 3)  # 哀求
draw_detailed_cc_cat('src/4.png', 4)  # 大哭
draw_detailed_cc_cat('src/5.png', 5)  # 非常伤心
draw_detailed_cc_cat('src/6.png', 6)  # 开心爱心眼（和好成功）

print("所有高质量CC猫图片生成完成！")
