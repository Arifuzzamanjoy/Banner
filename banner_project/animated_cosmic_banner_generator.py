#!/usr/bin/env python3
"""
Animated Cosmic Banner Generator
Creates an animated 728x90 banner with aligned motion effects
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
import math

class AnimatedCosmicBannerGenerator:
    def __init__(self, logo_dir="generated_logos"):
        self.logo_dir = logo_dir
        self.banner_width = 728
        self.banner_height = 90
        self.frame_count = 120  # 120 frames for 4 seconds per slide (60 frames = 2 seconds each slide)
        self.slide_duration = 60  # 60 frames per slide (2 seconds each for 4 total)
        
    def get_font(self, size, bold=False):
        """Get a font with fallbacks"""
        font_paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        ]
        
        for font_path in font_paths:
            try:
                return ImageFont.truetype(font_path, size)
            except:
                continue
        
        return ImageFont.load_default()

    def create_cosmic_background(self, frame_num):
        """Create animated cosmic gradient background with moving stars"""
        img = Image.new('RGB', (self.banner_width, self.banner_height), '#0f0f23')
        draw = ImageDraw.Draw(img)
        
        # Animated gradient shift
        time_offset = (frame_num / self.frame_count) * 2 * math.pi
        
        # Create gradient with animation
        for y in range(self.banner_height):
            ratio = y / self.banner_height
            
            # Add wave motion to gradient
            wave = math.sin(ratio * math.pi + time_offset) * 0.1
            adjusted_ratio = max(0, min(1, ratio + wave))
            
            r = int(15 + adjusted_ratio * 60)   # 15 -> 75
            g = int(15 + adjusted_ratio * 20)   # 15 -> 35  
            b = int(35 + adjusted_ratio * 120)  # 35 -> 155
            
            # Add subtle color cycling
            r += int(math.sin(time_offset) * 10)
            b += int(math.cos(time_offset * 1.5) * 15)
            
            r = max(0, min(255, r))
            g = max(0, min(255, g))
            b = max(0, min(255, b))
            
            color = (r, g, b)
            draw.line([(0, y), (self.banner_width, y)], fill=color)
        
        # Add animated stars
        import random
        random.seed(42)  # Consistent star positions
        
        for i in range(50):
            base_x = random.randint(0, self.banner_width)
            base_y = random.randint(0, self.banner_height)
            
            # Create floating motion
            float_offset_x = math.sin(time_offset + i * 0.5) * 3
            float_offset_y = math.cos(time_offset * 0.7 + i * 0.3) * 2
            
            x = int(base_x + float_offset_x)
            y = int(base_y + float_offset_y)
            
            # Keep stars within bounds
            x = max(0, min(self.banner_width - 1, x))
            y = max(0, min(self.banner_height - 1, y))
            
            size = random.randint(1, 3)
            
            # Animated brightness
            base_brightness = random.randint(150, 255)
            brightness_wave = math.sin(time_offset * 2 + i * 0.8) * 50
            brightness = int(base_brightness + brightness_wave)
            brightness = max(100, min(255, brightness))
            
            # Draw star with glow
            draw.ellipse([x-size//2, y-size//2, x+size//2, y+size//2], 
                        fill=(brightness, brightness, brightness))
            
            # Add animated glow
            if size > 1:
                glow_size = size + 2
                glow_brightness = brightness // 3
                draw.ellipse([x-glow_size//2, y-glow_size//2, x+glow_size//2, y+glow_size//2], 
                            fill=(glow_brightness, glow_brightness, glow_brightness))
        
        return img

    def load_and_resize_logo(self, logo_name, target_height=26):  # Increased from 24 to 26
        """Load and resize a generated logo with 10% increased width"""
        logo_path = os.path.join(self.logo_dir, f"{logo_name}_logo.png")
        
        try:
            logo = Image.open(logo_path)
            aspect_ratio = logo.width / logo.height
            new_width = int(target_height * aspect_ratio)
            # First reduce width by 30%, then increase by 10% (net: 23% reduction from original)
            compressed_width = int(new_width * 0.7)  # 30% reduction from original
            final_width = int(compressed_width * 1.1)  # 10% increase from compressed size
            logo = logo.resize((final_width, target_height), Image.Resampling.LANCZOS)
            return logo
            
        except Exception as e:
            print(f"Could not load logo {logo_name}: {e}")
            # Create fallback with same width adjustment
            fallback_width = int(70 * 0.7 * 1.1)  # Apply same adjustments to fallback
            fallback = Image.new('RGB', (fallback_width, target_height), 'white')
            draw = ImageDraw.Draw(fallback)
            font = self.get_font(14, bold=True)  # Increased from 12 to 14
            
            text = logo_name.upper()
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            x = (70 - text_width) // 2
            y = (target_height - text_height) // 2
            
            draw.text((x, y), text, fill='black', font=font)
            return fallback

    def create_animated_frame(self, frame_num):
        """Create a single frame of the animated banner - TWO SLIDE DESIGN"""
        
        # Determine which slide we're on (each slide lasts 60 frames = 2 seconds)
        slide_number = (frame_num // self.slide_duration) % 2
        slide_frame = frame_num % self.slide_duration
        
        # Create banner with cosmic background
        time_offset = slide_frame * 0.1  # Slower animation
        banner = self.create_cosmic_background(time_offset)
        draw = ImageDraw.Draw(banner)
        
        if slide_number == 0:
            # SLIDE 1: Niche Editorial Links + logos + Only $10
            self.create_slide_1(draw, banner, time_offset)
        else:
            # SLIDE 2: DR 92 + Traffic + Authority message
            self.create_slide_2(draw, banner, time_offset)
        
        # Add animated border glow
        glow_intensity = int(100 + math.sin(time_offset * 2) * 100)
        
        # Create glow effect
        glow = Image.new('RGBA', banner.size, (0, 0, 0, 0))
        glow_draw = ImageDraw.Draw(glow)
        
        border_width = 2
        glow_color = (138, 43, 226, glow_intensity)
        glow_draw.rectangle([border_width, border_width, 
                           banner.width - border_width, banner.height - border_width], 
                          outline=glow_color, width=border_width)
        
        # Apply blur to glow
        glow = glow.filter(ImageFilter.GaussianBlur(3))
        
        # Composite with banner
        result = Image.new('RGBA', banner.size, (0, 0, 0, 0))
        result.paste(glow, (0, 0))
        result.paste(banner, (0, 0))
        
        return result.convert('RGB')

    def create_slide_1(self, draw, banner, time_offset):
        """Create slide 1: Niche Editorial Links focus"""
        
        # Main highlight: "Niche Editorial Links" - LARGE AND CENTERED
        main_font = self.get_font(24, bold=True)  # Large font for main message
        main_text = "Niche Editorial Links"
        main_bbox = draw.textbbox((0, 0), main_text, font=main_font)
        main_width = main_bbox[2] - main_bbox[0]
        main_x = (self.banner_width - main_width) // 2
        main_y = 15  # Top position
        
        # Highlight with glow effect
        glow_intensity = int(100 + math.sin(time_offset * 1.5) * 30)
        for offset in [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]:
            draw.text((main_x + offset[0], main_y + offset[1]), 
                     main_text, fill=(255, 215, 0, glow_intensity//4), font=main_font)
        
        draw.text((main_x, main_y), main_text, fill='#ffd700', font=main_font)
        
        # Small logos below - COMPACT ROW
        logo_y = 45
        logo_height = 20  # Smaller logos
        logo_names = ['forbes', 'yahoo', 'ap', 'bbc', 'insider']
        logos = []
        
        for name in logo_names:
            logo = self.load_and_resize_logo(name, logo_height)
            logos.append(logo)
        
        # Center logos horizontally
        total_logo_width = sum(logo.width for logo in logos)
        logo_spacing = 6
        total_width = total_logo_width + logo_spacing * (len(logos) - 1)
        logo_start_x = (self.banner_width - total_width) // 2
        
        logo_x = logo_start_x
        for logo in logos:
            banner.paste(logo, (logo_x, logo_y))
            logo_x += logo.width + logo_spacing
        
        # "Only $10" - RIGHT SIDE
        price_font = self.get_font(18, bold=True)
        price_text = "Only $10"
        price_pulse = 1 + math.sin(time_offset * 2) * 0.1
        price_font_pulsed = self.get_font(int(18 * price_pulse), bold=True)
        
        price_bbox = draw.textbbox((0, 0), price_text, font=price_font)
        price_width = price_bbox[2] - price_bbox[0]
        price_x = self.banner_width - price_width - 20  # Right side with margin
        price_y = 65  # Bottom position
        
        draw.text((price_x, price_y), price_text, fill='#00ff7f', font=price_font_pulsed)

    def create_slide_2(self, draw, banner, time_offset):
        """Create slide 2: Statistics and authority message"""
        
        # Top row: DR 92 and Traffic stats
        stats_y = 20
        
        # DR 92 - LEFT SIDE
        dr_font = self.get_font(16, bold=True)
        dr_text = "DR 92"
        dr_x = 50
        draw.text((dr_x, stats_y), dr_text, fill='#ffd700', font=dr_font)
        
        # Lightning bolt
        bolt_font = self.get_font(18, bold=True)
        bolt_x = dr_x + 60
        bolt_bounce = math.sin(time_offset * 3) * 2
        draw.text((bolt_x, stats_y - 2 + bolt_bounce), "⚡", fill='#ffd700', font=bolt_font)
        
        # Traffic - RIGHT SIDE
        traffic_font = self.get_font(16, bold=True)
        traffic_text = "Traffic Upto 327 Million"
        traffic_bbox = draw.textbbox((0, 0), traffic_text, font=traffic_font)
        traffic_width = traffic_bbox[2] - traffic_bbox[0]
        traffic_x = self.banner_width - traffic_width - 50
        traffic_pulse = 1 + math.sin(time_offset * 2) * 0.08
        traffic_font_pulsed = self.get_font(int(16 * traffic_pulse), bold=True)
        draw.text((traffic_x, stats_y), traffic_text, fill='#00ff7f', font=traffic_font_pulsed)
        
        # Bottom: "Increase Authority, Increase Rank" - CENTERED
        authority_font = self.get_font(20, bold=True)
        authority_text = "Increase Authority • Increase Rank"
        authority_bbox = draw.textbbox((0, 0), authority_text, font=authority_font)
        authority_width = authority_bbox[2] - authority_bbox[0]
        authority_x = (self.banner_width - authority_width) // 2
        authority_y = 50
        
        # Highlight effect
        glow_intensity = int(80 + math.sin(time_offset * 1.8) * 40)
        for offset in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            draw.text((authority_x + offset[0], authority_y + offset[1]), 
                     authority_text, fill=(255, 100, 0, glow_intensity//3), font=authority_font)
        
        draw.text((authority_x, authority_y), authority_text, fill='#ff6b35', font=authority_font)

    def create_animated_banner_html(self):
        """Create HTML with CSS animations for web display"""
        html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Animated Cosmic Banner - Prwire.co</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700;900&display=swap');
        
        body {
            margin: 0;
            padding: 20px;
            background: #0a0a0a;
            font-family: 'Orbitron', Arial, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        
        .cosmic-banner {
            position: relative;
            width: 728px;
            height: 90px;
            background: linear-gradient(135deg, #0f0f23 0%, #1a0033 25%, #2d1b69 50%, #4c1d95 75%, #0f0f23 100%);
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 0 30px rgba(138, 43, 226, 0.8);
            animation: cosmic-pulse 4s ease-in-out infinite alternate;
        }
        
        .cosmic-background {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image: 
                radial-gradient(1px 1px at 20px 30px, rgba(255, 255, 255, 0.8), transparent),
                radial-gradient(1px 1px at 40px 70px, rgba(255, 255, 255, 0.6), transparent),
                radial-gradient(1px 1px at 90px 40px, rgba(255, 255, 255, 0.7), transparent),
                radial-gradient(2px 2px at 130px 80px, rgba(255, 255, 255, 0.4), transparent),
                radial-gradient(1px 1px at 160px 30px, rgba(255, 255, 255, 0.9), transparent);
            background-repeat: repeat;
            background-size: 200px 100px;
            animation: starfield-twinkle 3s ease-in-out infinite alternate;
        }
        
        .content {
            position: relative;
            z-index: 10;
            display: flex;
            align-items: center;
            justify-content: center;
            height: 100%;
            padding: 8px 12px;
            gap: 12px;
        }
        
        .business-info {
            flex: 0 0 140px;
            color: white;
            animation: float-gentle 6s ease-in-out infinite;
            display: flex;
            flex-direction: column;
            justify-content: center;
            height: 70px;
        }
        
        .company-name {
            font-size: 18px;
            font-weight: 900;
            color: #ffd700;
            text-shadow: 0 0 15px #ffd700, 0 0 25px #ffd700;
            animation: glow-pulse 2s ease-in-out infinite alternate;
            margin-bottom: 2px;
        }
        
        .price {
            font-size: 16px;
            font-weight: 900;
            color: #00ff7f;
            text-shadow: 0 0 12px #00ff7f, 0 0 20px #00ff7f;
            animation: price-pulse 1.5s ease-in-out infinite;
            margin-bottom: 2px;
        }
        
        .description {
            font-size: 10px;
            font-weight: 600;
            color: #e5e7eb;
            line-height: 1.2;
            text-shadow: 0 0 5px rgba(255, 255, 255, 0.7);
        }
        
        .media-outlets {
            flex: 1;
            text-align: center;
            display: flex;
            flex-direction: column;
            justify-content: center;
            height: 70px;
        }
        
        .outlets-title {
            font-size: 12px;
            font-weight: 700;
            color: #d1d5db;
            margin-bottom: 6px;
            text-shadow: 0 0 8px rgba(255, 255, 255, 0.7);
            animation: float-title 4s ease-in-out infinite;
        }
        
        .logos-container {
            display: flex;
            justify-content: center;
            gap: 5px;
            flex-wrap: wrap;
        }
        
        .logo-item {
            padding: 4px 7px;
            border-radius: 5px;
            font-size: 11px;
            font-weight: 800;
            text-align: center;
            min-width: 42px;
            height: 24px;
            display: flex;
            align-items: center;
            justify-content: center;
            border: 1px solid rgba(255, 255, 255, 0.3);
            transition: all 0.3s ease;
            animation: logo-wave 3s ease-in-out infinite;
            box-shadow: 0 0 8px rgba(138, 43, 226, 0.4);
        }
        
        .logo-item:nth-child(1) { background-color: #1e3a8a; color: #ffffff; animation-delay: 0s; }
        .logo-item:nth-child(2) { background-color: #7c3aed; color: #ffffff; animation-delay: 0.2s; }
        .logo-item:nth-child(3) { background-color: #ffffff; color: #000000; border-color: #ccc; animation-delay: 0.4s; }
        .logo-item:nth-child(4) { background-color: #06b6d4; color: #ffffff; animation-delay: 0.6s; }
        .logo-item:nth-child(5) { background-color: #000000; color: #ffffff; animation-delay: 0.8s; }
        .logo-item:nth-child(6) { background-color: #0ea5e9; color: #ffffff; animation-delay: 1s; }
        
        .stats {
            flex: 0 0 120px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            color: white;
            height: 70px;
        }
        
        .stat-item {
            text-align: center;
            flex: 1;
        }
        
        .dr-stat {
            color: #ffd700;
            animation: stat-bounce 2s ease-in-out infinite;
        }
        
        .traffic-stat {
            color: #00ff7f;
            animation: stat-pulse 2.5s ease-in-out infinite;
        }
        
        .rank-stat {
            color: #ff4500;
            animation: rank-boost 3s ease-in-out infinite;
        }
        
        .stat-number {
            font-size: 14px;
            font-weight: 900;
            text-shadow: 0 0 8px currentColor, 0 0 15px currentColor;
        }
        
        .stat-icon {
            font-size: 16px;
            animation: icon-glow 2s ease-in-out infinite alternate;
        }
        
        .stat-label {
            font-size: 10px;
            font-weight: 700;
            line-height: 1.1;
            text-shadow: 0 0 3px rgba(255, 255, 255, 0.5);
        }
        
        /* Animations */
        @keyframes cosmic-pulse {
            0% { box-shadow: 0 0 20px rgba(138, 43, 226, 0.6); }
            100% { box-shadow: 0 0 40px rgba(138, 43, 226, 0.9), inset 0 0 20px rgba(255, 255, 255, 0.1); }
        }
        
        @keyframes starfield-twinkle {
            0% { opacity: 0.7; transform: translateX(0px); }
            100% { opacity: 1; transform: translateX(5px); }
        }
        
        @keyframes float-gentle {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-2px); }
        }
        
        @keyframes glow-pulse {
            0% { text-shadow: 0 0 5px #ffd700, 0 0 10px #ffd700; }
            100% { text-shadow: 0 0 10px #ffd700, 0 0 15px #ffd700, 0 0 20px #ffa500; }
        }
        
        @keyframes price-pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }
        
        @keyframes float-title {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-1px); }
        }
        
        @keyframes logo-wave {
            0%, 100% { transform: translateY(0px) scale(1); box-shadow: 0 0 5px rgba(138, 43, 226, 0.3); }
            50% { transform: translateY(-2px) scale(1.02); box-shadow: 0 0 10px rgba(138, 43, 226, 0.6); }
        }
        
        @keyframes stat-bounce {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-3px); }
        }
        
        @keyframes stat-pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        
        @keyframes rank-boost {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-4px); }
        }
        
        @keyframes icon-glow {
            0% { text-shadow: 0 0 5px currentColor; transform: scale(1); }
            100% { text-shadow: 0 0 10px currentColor, 0 0 15px currentColor; transform: scale(1.1); }
        }
    </style>
</head>
<body>
    <div class="cosmic-banner">
        <div class="cosmic-background"></div>
        
        <div class="content">
            <div class="business-info">
                <div class="company-name">Prwire.co</div>
                <div class="price">Only $10</div>
                <div class="description">Editorial Links<br>from Popular<br>Sites</div>
            </div>
            
            <div class="media-outlets">
                <div class="outlets-title">Premium Media Outlets</div>
                <div class="logos-container">
                    <div class="logo-item">Forbes</div>
                    <div class="logo-item">yahoo!</div>
                    <div class="logo-item">AP</div>
                    <div class="logo-item">HT</div>
                    <div class="logo-item">BBC</div>
                    <div class="logo-item">INSIDER</div>
                </div>
            </div>
            
            <div class="stats">
                <div class="stat-item dr-stat">
                    <div class="stat-label">DR 92</div>
                    <div class="stat-icon">⚡</div>
                </div>
                <div class="stat-item traffic-stat">
                    <div class="stat-number">327M</div>
                    <div class="stat-label">Traffic<br>Upto</div>
                </div>
                <div class="stat-item rank-stat">
                    <div class="stat-icon">↑</div>
                    <div class="stat-label">Rank<br>Boost</div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>'''
        
        return html_content

    def generate_animation_frames(self, output_dir="animation_frames"):
        """Generate all animation frames"""
        os.makedirs(output_dir, exist_ok=True)
        
        frames = []
        
        print(f"🎬 Generating {self.frame_count} animation frames...")
        
        for frame_num in range(self.frame_count):
            frame = self.create_animated_frame(frame_num)
            
            # Save frame
            frame_filename = f"frame_{frame_num:03d}.png"
            frame_path = os.path.join(output_dir, frame_filename)
            frame.save(frame_path, 'PNG')
            
            frames.append(frame_path)
            
            if frame_num % 10 == 0:
                print(f"✅ Generated frame {frame_num + 1}/{self.frame_count}")
        
        print(f"🎥 All frames saved to {output_dir}/")
        return frames

    def create_animated_html(self, filename="animated_cosmic_banner.html"):
        """Create animated HTML version"""
        html_content = self.create_animated_banner_html()
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return filename

def main():
    print("🚀 Creating Animated Cosmic Banner with Aligned Motion...")
    
    generator = AnimatedCosmicBannerGenerator()
    
    # Check if logos exist
    if not os.path.exists(generator.logo_dir):
        print(f"❌ Logo directory {generator.logo_dir} not found!")
        print("Please run company_logo_generator.py first.")
        return
    
    # Create animated HTML version (much faster and smoother)
    html_filename = generator.create_animated_html()
    print(f"✅ Created animated HTML banner: {html_filename}")
    
    # Optionally generate frames (for GIF creation)
    generate_frames = input("🎬 Generate animation frames for GIF? (y/N): ").lower().strip() == 'y'
    
    if generate_frames:
        frames = generator.generate_animation_frames()
        print(f"🎥 Generated {len(frames)} frames for animation")
        print("💡 You can use these frames to create a GIF with external tools")
    
    print("🌟 Animation complete! Open the HTML file in a browser to see the smooth animated banner.")

if __name__ == "__main__":
    main()
