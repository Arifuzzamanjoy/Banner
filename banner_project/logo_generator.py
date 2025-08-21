#!/usr/bin/env python3
"""
Logo Generator - Create popular company logos programmatically
Generates Forbes, Yahoo, AP News, HT, BBC, MSN logos using PIL
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_logo_directory():
    """Create directory for generated logos"""
    logo_dir = "generated_logos"
    if not os.path.exists(logo_dir):
        os.makedirs(logo_dir)
    return logo_dir

def get_font(size=24, bold=False):
    """Get font with fallback options"""
    font_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/System/Library/Fonts/Arial.ttf",
        "/Windows/Fonts/arial.ttf"
    ]
    
    for font_path in font_paths:
        try:
            if os.path.exists(font_path):
                return ImageFont.truetype(font_path, size)
        except:
            continue
    
    # Fallback to default font
    try:
        return ImageFont.load_default()
    except:
        return None

def create_forbes_logo():
    """Create Forbes logo - Blue background with white text"""
    width, height = 120, 40
    img = Image.new('RGB', (width, height), '#1e3a8a')  # Forbes blue
    draw = ImageDraw.Draw(img)
    
    # Add Forbes text
    font = get_font(20, bold=True)
    text = "FORBES"
    if font:
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        draw.text((x, y), text, fill='white', font=font)
    else:
        draw.text((25, 15), text, fill='white')
    
    return img

def create_yahoo_logo():
    """Create Yahoo logo - Purple background with white text"""
    width, height = 120, 40
    img = Image.new('RGB', (width, height), '#7c3aed')  # Yahoo purple
    draw = ImageDraw.Draw(img)
    
    # Add Yahoo text with exclamation
    font = get_font(18, bold=True)
    text = "yahoo!"
    if font:
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        draw.text((x, y), text, fill='white', font=font)
    else:
        draw.text((20, 15), text, fill='white')
    
    return img

def create_ap_logo():
    """Create AP News logo - Red and white design"""
    width, height = 120, 40
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    # Red circle for AP
    circle_size = 30
    circle_x = 15
    circle_y = (height - circle_size) // 2
    draw.ellipse([circle_x, circle_y, circle_x + circle_size, circle_y + circle_size], 
                 fill='#cc0000', outline='#cc0000')
    
    # White AP text in circle
    font = get_font(14, bold=True)
    if font:
        draw.text((circle_x + 7, circle_y + 8), "AP", fill='white', font=font)
    else:
        draw.text((circle_x + 8, circle_y + 10), "AP", fill='white')
    
    # NEWS text
    font_news = get_font(16, bold=True)
    if font_news:
        draw.text((55, 12), "NEWS", fill='#333333', font=font_news)
    else:
        draw.text((55, 15), "NEWS", fill='#333333')
    
    return img

def create_ht_logo():
    """Create Hindustan Times logo - Teal background"""
    width, height = 120, 40
    img = Image.new('RGB', (width, height), '#06b6d4')  # Teal
    draw = ImageDraw.Draw(img)
    
    # Add HT text
    font = get_font(24, bold=True)
    text = "HT"
    if font:
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        draw.text((x, y), text, fill='white', font=font)
    else:
        draw.text((45, 10), text, fill='white')
    
    return img

def create_bbc_logo():
    """Create BBC logo - Black background with white text"""
    width, height = 120, 40
    img = Image.new('RGB', (width, height), 'black')
    draw = ImageDraw.Draw(img)
    
    # Add BBC text in boxes
    font = get_font(16, bold=True)
    letters = ['B', 'B', 'C']
    box_width = 25
    start_x = (width - (len(letters) * box_width)) // 2
    
    for i, letter in enumerate(letters):
        x = start_x + (i * box_width)
        y = 5
        # Draw white box
        draw.rectangle([x, y, x + box_width - 2, y + 30], fill='white', outline='white')
        # Draw black letter
        if font:
            draw.text((x + 7, y + 7), letter, fill='black', font=font)
        else:
            draw.text((x + 8, y + 10), letter, fill='black')
    
    return img

def create_msn_logo():
    """Create MSN logo - Blue gradient style"""
    width, height = 120, 40
    img = Image.new('RGB', (width, height), '#0ea5e9')  # MSN blue
    draw = ImageDraw.Draw(img)
    
    # Add MSN text
    font = get_font(20, bold=True)
    text = "MSN"
    if font:
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        draw.text((x, y), text, fill='white', font=font)
    else:
        draw.text((40, 15), text, fill='white')
    
    return img

def create_insider_logo():
    """Create Business Insider logo"""
    width, height = 120, 40
    img = Image.new('RGB', (width, height), '#1a202c')  # Dark background
    draw = ImageDraw.Draw(img)
    
    # Add INSIDER text
    font = get_font(14, bold=True)
    text = "INSIDER"
    if font:
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        draw.text((x, y), text, fill='#00d4ff', font=font)
    else:
        draw.text((25, 15), text, fill='#00d4ff')
    
    return img

def generate_all_logos():
    """Generate all company logos"""
    logo_dir = create_logo_directory()
    
    logos = {
        'forbes': create_forbes_logo,
        'yahoo': create_yahoo_logo,
        'ap_news': create_ap_logo,
        'hindustan_times': create_ht_logo,
        'bbc': create_bbc_logo,
        'msn': create_msn_logo,
        'insider': create_insider_logo
    }
    
    print("🎨 Generating company logos...")
    generated_files = []
    
    for name, create_func in logos.items():
        try:
            logo_img = create_func()
            filename = f"{logo_dir}/{name}_logo.png"
            logo_img.save(filename, 'PNG')
            print(f"✅ Created: {filename}")
            generated_files.append(filename)
        except Exception as e:
            print(f"❌ Error creating {name} logo: {e}")
    
    return generated_files

def create_logo_showcase():
    """Create a showcase image with all logos"""
    logo_dir = create_logo_directory()
    
    # Create showcase image
    showcase_width = 800
    showcase_height = 200
    showcase = Image.new('RGB', (showcase_width, showcase_height), '#f8f9fa')
    
    # Load and arrange logos
    logos = ['forbes', 'yahoo', 'ap_news', 'hindustan_times', 'bbc', 'msn', 'insider']
    x_offset = 50
    y_offset = 80
    spacing = 100
    
    for i, logo_name in enumerate(logos):
        logo_path = f"{logo_dir}/{logo_name}_logo.png"
        if os.path.exists(logo_path):
            try:
                logo_img = Image.open(logo_path)
                x = x_offset + (i * spacing)
                if x + logo_img.width < showcase_width:
                    showcase.paste(logo_img, (x, y_offset))
            except Exception as e:
                print(f"Error adding {logo_name} to showcase: {e}")
    
    # Add title
    draw = ImageDraw.Draw(showcase)
    font = get_font(24, bold=True)
    title = "Generated Company Logos"
    if font:
        bbox = draw.textbbox((0, 0), title, font=font)
        title_width = bbox[2] - bbox[0]
        x = (showcase_width - title_width) // 2
        draw.text((x, 20), title, fill='#333333', font=font)
    else:
        draw.text((250, 20), title, fill='#333333')
    
    showcase_path = f"{logo_dir}/logo_showcase.png"
    showcase.save(showcase_path, 'PNG')
    print(f"🖼️  Created logo showcase: {showcase_path}")
    
    return showcase_path

if __name__ == "__main__":
    print("🚀 Starting Logo Generation...")
    generated_files = generate_all_logos()
    showcase_path = create_logo_showcase()
    
    print(f"\n✨ Generation complete!")
    print(f"📁 Generated {len(generated_files)} logos in 'generated_logos/' directory")
    print(f"🖼️  Showcase image: {showcase_path}")
    print("\nGenerated logos:")
    for file in generated_files:
        print(f"   • {file}")
