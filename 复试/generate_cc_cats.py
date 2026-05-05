from PIL import Image, ImageDraw
import os

os.makedirs('src', exist_ok=True)

def draw_cc_cat(filename, emotion):
    """绘制CC猫风格的图片"""
    img = Image.new('RGB', (300, 350), color=(240, 240, 240))
    draw = ImageDraw.Draw(img)
    
    # 颜色定义
    cat_color = (255, 250, 205)  # 浅黄色
    outline_color = (101, 67, 33)  # 深棕色
    pink_color = (255, 192, 203)  # 粉红色
    
    # 绘制头部（大圆形）
    head_bbox = [60, 40, 240, 180]
    draw.ellipse(head_bbox, fill=cat_color, outline=outline_color, width=3)
    
    # 绘制耳朵
    # 左耳
    draw.polygon([(90, 40), (70, 10), (110, 30)], fill=cat_color, outline=outline_color)
    draw.line([(90, 40), (70, 10), (110, 30), (90, 40)], fill=outline_color, width=3)
    # 右耳
    draw.polygon([(210, 40), (230, 10), (190, 30)], fill=cat_color, outline=outline_color)
    draw.line([(210, 40), (230, 10), (190, 30), (210, 40)], fill=outline_color, width=3)
    
    # 绘制耳朵内部
    draw.ellipse([85, 50, 105, 70], fill=(200, 200, 200), outline=outline_color, width=1)
    draw.ellipse([195, 50, 215, 70], fill=(200, 200, 200), outline=outline_color, width=1)
    
    # 绘制眼睛
    if emotion == 1:  # 开心（闭眼）
        # 左眼
        draw.arc([80, 90, 130, 130], 0, 180, fill=outline_color, width=4)
        # 右眼
        draw.arc([170, 90, 220, 130], 0, 180, fill=outline_color, width=4)
    elif emotion == 2:  # 委屈（睁眼，有泪）
        # 左眼
        draw.ellipse([85, 95, 125, 125], fill=(255, 255, 255), outline=outline_color, width=2)
        draw.ellipse([100, 105, 110, 115], fill=outline_color)
        # 右眼
        draw.ellipse([175, 95, 215, 125], fill=(255, 255, 255), outline=outline_color, width=2)
        draw.ellipse([190, 105, 200, 115], fill=outline_color)
        # 眼泪
        draw.ellipse([100, 125, 110, 140], fill=(135, 206, 235))
        draw.ellipse([190, 125, 200, 140], fill=(135, 206, 235))
    elif emotion == 3:  # 哀求（睁眼，大眼泪）
        # 左眼
        draw.ellipse([85, 95, 125, 125], fill=(255, 255, 255), outline=outline_color, width=2)
        draw.ellipse([100, 105, 110, 115], fill=outline_color)
        # 右眼
        draw.ellipse([175, 95, 215, 125], fill=(255, 255, 255), outline=outline_color, width=2)
        draw.ellipse([190, 105, 200, 115], fill=outline_color)
        # 大眼泪
        draw.ellipse([98, 125, 112, 150], fill=(135, 206, 235))
        draw.ellipse([188, 125, 202, 150], fill=(135, 206, 235))
    elif emotion == 4:  # 大哭（睁眼，很多眼泪）
        # 左眼
        draw.ellipse([85, 95, 125, 125], fill=(255, 255, 255), outline=outline_color, width=2)
        draw.ellipse([100, 105, 110, 115], fill=outline_color)
        # 右眼
        draw.ellipse([175, 95, 215, 125], fill=(255, 255, 255), outline=outline_color, width=2)
        draw.ellipse([190, 105, 200, 115], fill=outline_color)
        # 多个眼泪
        draw.ellipse([98, 125, 112, 150], fill=(135, 206, 235))
        draw.ellipse([98, 150, 112, 170], fill=(135, 206, 235))
        draw.ellipse([188, 125, 202, 150], fill=(135, 206, 235))
        draw.ellipse([188, 150, 202, 170], fill=(135, 206, 235))
    elif emotion == 5:  # 非常伤心（闭眼，眼泪）
        # 左眼（闭眼）
        draw.arc([80, 90, 130, 130], 0, 180, fill=outline_color, width=4)
        # 右眼（闭眼）
        draw.arc([170, 90, 220, 130], 0, 180, fill=outline_color, width=4)
        # 眼泪
        draw.ellipse([98, 130, 112, 160], fill=(135, 206, 235))
        draw.ellipse([188, 130, 202, 160], fill=(135, 206, 235))
    elif emotion == 6:  # 开心爱心眼（和好成功）
        # 左眼爱心
        draw.polygon([(95, 95), (105, 85), (115, 95), (105, 110)], fill=(255, 20, 147), outline=outline_color)
        # 右眼爱心
        draw.polygon([(185, 95), (195, 85), (205, 95), (195, 110)], fill=(255, 20, 147), outline=outline_color)
    
    # 绘制胡须
    whisker_y = 140
    # 左胡须
    draw.line([(60, whisker_y - 5), (30, whisker_y - 8)], fill=outline_color, width=3)
    draw.line([(60, whisker_y), (20, whisker_y)], fill=outline_color, width=3)
    draw.line([(60, whisker_y + 5), (30, whisker_y + 8)], fill=outline_color, width=3)
    # 右胡须
    draw.line([(240, whisker_y - 5), (270, whisker_y - 8)], fill=outline_color, width=3)
    draw.line([(240, whisker_y), (280, whisker_y)], fill=outline_color, width=3)
    draw.line([(240, whisker_y + 5), (270, whisker_y + 8)], fill=outline_color, width=3)
    
    # 绘制鼻子
    draw.polygon([(150, 150), (145, 160), (155, 160)], fill=pink_color, outline=outline_color, width=1)
    
    # 绘制嘴巴
    if emotion == 1 or emotion == 6:  # 开心
        draw.arc([130, 155, 170, 180], 0, 180, fill=outline_color, width=3)
        # 舌头
        draw.ellipse([145, 175, 155, 190], fill=pink_color, outline=outline_color, width=1)
    elif emotion == 2:  # 委屈
        draw.line([(140, 165), (160, 165)], fill=outline_color, width=3)
    elif emotion == 3 or emotion == 4 or emotion == 5:  # 哭泣
        draw.arc([130, 165, 170, 185], 180, 360, fill=outline_color, width=3)
    
    # 绘制腮红
    draw.ellipse([50, 130, 80, 160], fill=pink_color, outline=None)
    draw.ellipse([220, 130, 250, 160], fill=pink_color, outline=None)
    
    # 绘制身体
    body_bbox = [80, 180, 220, 300]
    draw.ellipse(body_bbox, fill=cat_color, outline=outline_color, width=3)
    
    # 绘制前腿
    draw.ellipse([100, 290, 130, 330], fill=cat_color, outline=outline_color, width=3)
    draw.ellipse([170, 290, 200, 330], fill=cat_color, outline=outline_color, width=3)
    
    # 绘制肚子圆圈
    draw.ellipse([120, 210, 180, 270], fill=(255, 255, 255), outline=(200, 200, 200), width=2)
    
    # 绘制肚子表情（根据情绪）
    if emotion == 1 or emotion == 6:  # 开心
        draw.line([(145, 235), (155, 235)], fill=outline_color, width=2)
        draw.arc([(140, 235), (160, 250)], 0, 180, fill=outline_color, width=2)
    else:  # 伤心
        draw.line([(145, 235), (155, 235)], fill=outline_color, width=2)
        draw.arc([(140, 240), (160, 255)], 180, 360, fill=outline_color, width=2)
    
    # 保存图片
    img.save(filename)
    print(f"已生成: {filename}")

# 生成6张图片
draw_cc_cat('src/1.png', 1)  # 开心笑脸
draw_cc_cat('src/2.png', 2)  # 委屈
draw_cc_cat('src/3.png', 3)  # 哀求
draw_cc_cat('src/4.png', 4)  # 大哭
draw_cc_cat('src/5.png', 5)  # 非常伤心
draw_cc_cat('src/6.png', 6)  # 开心爱心眼（和好成功）

print("所有CC猫图片生成完成！")
