#!/usr/bin/env python3
"""
Animated BHW Banner Generator for Prwire.co
Creates an animated 728x90 banner with BlackHat World theme
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
import math

class AnimatedBHWBannerGenerator:
    def __init__(self, logo_dir="generated_logos"):
        self.logo_dir = logo_dir
        self.banner_width = 728
        self.banner_height = 90
        self.frame_count = 120  # 120 frames total
        self.slide_duration = 60  # 60 frames per slide (3 seconds each)
        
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

    def create_bhw_background(self, frame_num):
        """Create BlackHat World themed background - dark professional style"""
        img = Image.new('RGB', (self.banner_width, self.banner_height), '#1a1a1a')
        draw = ImageDraw.Draw(img)
        
        # BHW signature colors: dark grays and subtle gradients
        time_offset = (frame_num / self.frame_count) * 2 * math.pi
        
        # Create subtle gradient with BHW-style colors
        for y in range(self.banner_height):
            ratio = y / self.banner_height
            
            # Very subtle animation
            wave = math.sin(ratio * math.pi + time_offset) * 0.05
            adjusted_ratio = max(0, min(1, ratio + wave))
            
            # BHW color scheme: dark grays with subtle blue tint
            r = int(26 + adjusted_ratio * 15)   # 26 -> 41 (dark grays)
            g = int(26 + adjusted_ratio * 15)   # 26 -> 41
            b = int(30 + adjusted_ratio * 25)   # 30 -> 55 (subtle blue tint)
            
            # Very subtle color cycling
            r += int(math.sin(time_offset) * 3)
            b += int(math.cos(time_offset * 1.2) * 5)
            
            r = max(20, min(60, r))
            g = max(20, min(60, g))
            b = max(25, min(70, b))
            
            color = (r, g, b)
            draw.line([(0, y), (self.banner_width, y)], fill=color)
        
        # Add subtle geometric pattern (BHW style)
        pattern_alpha = int(20 + math.sin(time_offset) * 10)
        
        # Create subtle diagonal lines pattern
        for i in range(0, self.banner_width + self.banner_height, 40):
            x1 = i
            y1 = 0
            x2 = i - self.banner_height
            y2 = self.banner_height
            
            if x1 >= 0 and x2 <= self.banner_width:
                draw.line([(x1, y1), (x2, y2)], fill=(50, 50, 60), width=1)
        
        # Add corner accents (BHW style)
        accent_color = (100, 100, 120)
        
        # Top-left corner accent
        draw.polygon([(0, 0), (30, 0), (0, 15)], fill=accent_color)
        
        # Bottom-right corner accent  
        draw.polygon([(self.banner_width, self.banner_height), 
                     (self.banner_width-30, self.banner_height), 
                     (self.banner_width, self.banner_height-15)], fill=accent_color)
        
        return img

    def load_and_resize_logo(self, logo_name, target_height=26):
        """Load and resize a generated logo"""
        logo_path = os.path.join(self.logo_dir, f"{logo_name}_logo.png")
        
        try:
            logo = Image.open(logo_path)
            aspect_ratio = logo.width / logo.height
            new_width = int(target_height * aspect_ratio)
            # Optimize width for BHW layout
            final_width = int(new_width * 0.8)  # Slightly compressed for better spacing
            logo = logo.resize((final_width, target_height), Image.Resampling.LANCZOS)
            return logo
            
        except Exception as e:
            print(f"Could not load logo {logo_name}: {e}")
            # Create fallback
            fallback_width = int(70 * 0.8)
            fallback = Image.new('RGB', (fallback_width, target_height), 'white')
            draw = ImageDraw.Draw(fallback)
            font = self.get_font(14, bold=True)
            
            text = logo_name.upper()
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            x = (fallback_width - text_width) // 2
            y = (target_height - text_height) // 2
            
            draw.text((x, y), text, fill='black', font=font)
            return fallback

    def create_animated_frame(self, frame_num):
        """Create a single frame of the animated banner - TWO SLIDE DESIGN"""
        
        # Determine which slide we're on (each slide lasts 60 frames = 3 seconds)
        slide_number = (frame_num // self.slide_duration) % 2
        slide_frame = frame_num % self.slide_duration
        
        # Create banner with BHW background
        banner = self.create_bhw_background(frame_num)
        draw = ImageDraw.Draw(banner)
        
        if slide_number == 0:
            # SLIDE 1: Niche Editorial Links + logos + Only $10 + Prwire.co
            self.create_slide_1(draw, banner, slide_frame)
        else:
            # SLIDE 2: DR 92 + Traffic + Authority message + Prwire.co
            self.create_slide_2(draw, banner, slide_frame)
        
        # Add subtle BHW-style border
        border_color = (80, 80, 100)
        draw.rectangle([0, 0, banner.width-1, banner.height-1], outline=border_color, width=1)
        
        # Add inner highlight border
        highlight_intensity = int(60 + math.sin(frame_num * 0.1) * 20)
        highlight_color = (highlight_intensity, highlight_intensity, highlight_intensity + 20)
        draw.rectangle([1, 1, banner.width-2, banner.height-2], outline=highlight_color, width=1)
        
        return banner

    def create_slide_1(self, draw, banner, frame_num):
        """Create slide 1: Niche Editorial Links focus with Prwire.co branding"""
        
        # Company branding: "Prwire.co" - PUSHED DOWN AND MORE RIGHT, MUCH LARGER FONT
        brand_font = self.get_font(32, bold=True)  # 4/5 steps larger (was 18, now 32)
        brand_text = "Prwire.co"
        brand_x = 35  # More to the right (was 20)
        brand_y = 15  # Much lower (was 5)
        
        # Add background highlight for better visibility
        brand_bbox = draw.textbbox((0, 0), brand_text, font=brand_font)
        brand_width = brand_bbox[2] - brand_bbox[0]
        brand_height = brand_bbox[3] - brand_bbox[1]
        draw.rectangle([brand_x - 3, brand_y - 1, brand_x + brand_width + 3, brand_y + brand_height + 1], 
                      fill=(50, 50, 70), outline=(80, 80, 100), width=1)
        draw.text((brand_x, brand_y), brand_text, fill='#ffffff', font=brand_font)
        
        # Main highlight: "Niche Editorial Links" - PERFECTLY CENTERED WITH EQUAL SPACE
        main_font = self.get_font(22, bold=True)  # Balanced size
        main_text = "Niche Editorial Links"
        main_bbox = draw.textbbox((0, 0), main_text, font=main_font)
        main_width = main_bbox[2] - main_bbox[0]
        main_height = main_bbox[3] - main_bbox[1]
        main_x = (self.banner_width - main_width) // 2
        
        # Calculate perfect center: Banner height (90) - main text height - logo space (20)
        # This gives equal space above and below the content group
        content_group_height = main_height + 20 + 18  # main text + spacing + logo height
        main_y = (self.banner_height - content_group_height) // 2  # Perfect center
        
        # Enhanced visibility with strong contrast and glow
        # Background highlight for better visibility
        highlight_padding = 4
        draw.rectangle([main_x - highlight_padding, main_y - 2, 
                       main_x + main_width + highlight_padding, main_y + 24], 
                      fill=(40, 40, 60), outline=(60, 60, 80), width=1)
        
        # Text with strong glow effect for maximum visibility
        glow_color = (255, 215, 0)  # Bright gold
        for offset in range(1, 3):
            for dx in [-offset, 0, offset]:
                for dy in [-offset, 0, offset]:
                    if dx != 0 or dy != 0:
                        draw.text((main_x + dx, main_y + dy), 
                                 main_text, fill=glow_color, font=main_font)
        
        # Main text in bright white for maximum contrast
        draw.text((main_x, main_y), main_text, fill='#ffffff', font=main_font)
        
        # Compact logos row - POSITIONED AS PART OF CENTERED CONTENT GROUP
        logo_y = main_y + main_height + 20  # 20px separation from main text
        logo_height = 16  # Slightly smaller for better proportion
        logo_names = ['forbes', 'yahoo', 'ap', 'bbc', 'insider']
        logos = []
        
        for name in logo_names:
            logo = self.load_and_resize_logo(name, logo_height)
            logos.append(logo)
        
        # Center logos horizontally
        total_logo_width = sum(logo.width for logo in logos)
        logo_spacing = 6  # Reduced spacing for better fit
        total_width = total_logo_width + logo_spacing * (len(logos) - 1)
        logo_start_x = (self.banner_width - total_width) // 2
        
        logo_x = logo_start_x
        for logo in logos:
            banner.paste(logo, (logo_x, logo_y))
            logo_x += logo.width + logo_spacing
        
        # "Only $10" - RIGHT SIDE with pulsing effect
        price_font = self.get_font(20, bold=True)
        price_text = "Only $10"
        pulse = 1 + math.sin(frame_num * 0.2) * 0.15
        price_font_pulsed = self.get_font(int(20 * pulse), bold=True)
        
        price_bbox = draw.textbbox((0, 0), price_text, font=price_font)
        price_width = price_bbox[2] - price_bbox[0]
        price_x = self.banner_width - price_width - 20
        price_y = 30
        
        # Price with background highlight
        draw.rectangle([price_x - 4, price_y - 2, price_x + price_width + 4, price_y + 22], 
                      fill=(0, 100, 0), outline=(0, 150, 0), width=1)
        draw.text((price_x, price_y), price_text, fill='#00ff7f', font=price_font_pulsed)

    def create_slide_2(self, draw, banner, frame_num):
        """Create slide 2: Statistics and authority message with Prwire.co branding"""
        
        # Company branding: "Prwire.co" - PUSHED DOWN AND MORE RIGHT, MUCH LARGER FONT (CONSISTENT WITH SLIDE 1)
        brand_font = self.get_font(32, bold=True)  # 4/5 steps larger (matching slide 1)
        brand_text = "Prwire.co"
        brand_x = 35  # More to the right (matching slide 1)
        brand_y = 15  # Much lower (matching slide 1)
        
        # Add background highlight for better visibility
        brand_bbox = draw.textbbox((0, 0), brand_text, font=brand_font)
        brand_width = brand_bbox[2] - brand_bbox[0]
        brand_height = brand_bbox[3] - brand_bbox[1]
        draw.rectangle([brand_x - 3, brand_y - 1, brand_x + brand_width + 3, brand_y + brand_height + 1], 
                      fill=(50, 50, 70), outline=(80, 80, 100), width=1)
        draw.text((brand_x, brand_y), brand_text, fill='#ffffff', font=brand_font)
        
        # Professional layout: PERFECTLY CENTERED WITH EQUAL SPACE ABOVE AND BELOW
        # Calculate center position for content group (traffic + authority)
        traffic_font = self.get_font(18, bold=True)  # Increased size as main element
        traffic_text = "Traffic Upto 327 Million"
        traffic_bbox = draw.textbbox((0, 0), traffic_text, font=traffic_font)
        traffic_width = traffic_bbox[2] - traffic_bbox[0]
        traffic_height = traffic_bbox[3] - traffic_bbox[1]
        
        # Calculate perfect center for content group
        authority_height = 16  # Estimated authority text height
        content_group_height = traffic_height + 20 + authority_height  # traffic + spacing + authority
        traffic_y = (self.banner_height - content_group_height) // 2  # Perfect center
        
        # Traffic - CENTER (main focus)
        traffic_x = (self.banner_width - traffic_width) // 2
        
        # Background highlight for traffic
        draw.rectangle([traffic_x - 4, traffic_y - 2, traffic_x + traffic_width + 4, traffic_y + 20], 
                      fill=(0, 40, 60), outline=(0, 70, 100), width=1)
        draw.text((traffic_x, traffic_y), traffic_text, fill='#87ceeb', font=traffic_font)
        
        # DR 92 - RIGHT SIDE (professional positioning)
        dr_font = self.get_font(16, bold=True)  # Slightly smaller as supporting element
        dr_text = "DR 92"
        dr_bbox = draw.textbbox((0, 0), dr_text, font=dr_font)
        dr_width = dr_bbox[2] - dr_bbox[0]
        dr_x = self.banner_width - dr_width - 80  # Right side with proper margin
        
        # Background highlight for DR (same Y position as traffic)
        draw.rectangle([dr_x - 4, traffic_y - 2, dr_x + dr_width + 4, traffic_y + 18], 
                      fill=(60, 40, 0), outline=(100, 70, 0), width=1)
        draw.text((dr_x, traffic_y), dr_text, fill='#ffd700', font=dr_font)
        
        # Lightning bolt with animation - RIGHT OF DR
        bolt_font = self.get_font(18, bold=True)
        bolt_x = dr_x + dr_width + 8
        bolt_bounce = math.sin(frame_num * 0.3) * 2
        draw.text((bolt_x, traffic_y - 1 + bolt_bounce), "⚡", fill='#ffd700', font=bolt_font)
        
        # Bottom message: Authority - PART OF CENTERED CONTENT GROUP
        authority_y = traffic_y + traffic_height + 20  # 20px below traffic
        authority_font = self.get_font(14, bold=True)  # Slightly smaller for balance
        authority_text = "Increase Authority • Increase Rank"
        authority_bbox = draw.textbbox((0, 0), authority_text, font=authority_font)
        authority_width = authority_bbox[2] - authority_bbox[0]
        authority_x = (self.banner_width - authority_width) // 2
        
        # Pulsing effect
        pulse = 1 + math.sin(frame_num * 0.25) * 0.08  # Reduced pulse for professionalism
        authority_font_pulsed = self.get_font(int(14 * pulse), bold=True)
        
        # Background highlight for authority message
        draw.rectangle([authority_x - 6, authority_y - 2, authority_x + authority_width + 6, authority_y + 16], 
                      fill=(40, 0, 40), outline=(80, 0, 80), width=1)
        draw.text((authority_x, authority_y), authority_text, fill='#ff69b4', font=authority_font_pulsed)

    def generate_banner(self):
        """Generate the complete animated banner"""
        print("🚀 Creating Animated BHW Banner for Prwire.co...")
        
        # Create output directory for frames
        frames_dir = "animation_frames"
        if not os.path.exists(frames_dir):
            os.makedirs(frames_dir)
        
        # Generate HTML version
        html_content = self.create_html_banner()
        with open("animated_bhw_banner.html", "w") as f:
            f.write(html_content)
        print("✅ Created animated HTML banner: animated_bhw_banner.html")
        
        # Generate animation frames
        print(f"🎬 Generating {self.frame_count} animation frames...")
        
        for frame_num in range(self.frame_count):
            frame = self.create_animated_frame(frame_num)
            frame_path = os.path.join(frames_dir, f"frame_{frame_num:03d}.png")
            frame.save(frame_path)
            
            if (frame_num + 1) % 20 == 0:
                print(f"✅ Generated frame {frame_num + 1}/{self.frame_count}")
        
        print(f"🎥 All frames saved to {frames_dir}/")
        print("🌟 BHW Banner animation complete!")
        print("📄 HTML preview: animated_bhw_banner.html")
        print("🎬 Animation frames ready for GIF creation")

    def create_html_banner(self):
        """Create HTML version of the animated banner"""
        return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Prwire.co - BHW Animated Banner</title>
    <style>
        body {
            margin: 0;
            padding: 20px;
            background: #000;
            font-family: 'Arial', sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        
        .banner-container {
            position: relative;
            width: 728px;
            height: 90px;
            background: linear-gradient(135deg, #1a1a1a 0%, #2a2a2a 50%, #1a1a1a 100%);
            border: 2px solid #505070;
            overflow: hidden;
            cursor: pointer;
            animation: borderGlow 3s ease-in-out infinite;
        }
        
        @keyframes borderGlow {
            0%, 100% { border-color: #505070; }
            50% { border-color: #808090; }
        }
        
        .banner-content {
            position: absolute;
            width: 100%;
            height: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .slide {
            position: absolute;
            width: 100%;
            height: 100%;
            opacity: 0;
            animation: slideShow 6s infinite;
        }
        
        .slide:nth-child(1) { animation-delay: 0s; }
        .slide:nth-child(2) { animation-delay: 3s; }
        
        @keyframes slideShow {
            0% { opacity: 0; }
            8.33% { opacity: 1; }
            41.67% { opacity: 1; }
            50% { opacity: 0; }
            100% { opacity: 0; }
        }
        
        .brand {
            position: absolute;
            top: 15px;  /* Pushed down more (matching generator) */
            left: 35px; /* More to the right (matching generator) */
            color: white;
            font-size: 18px;  /* Consistent with generator */
            font-weight: bold;
            background: rgba(50, 50, 70, 0.8);
            padding: 1px 4px;
            border: 1px solid rgba(80, 80, 100, 0.8);
            border-radius: 3px;
        }
        
        .main-text {
            position: absolute;
            top: 50%;  /* Perfect center */
            left: 50%;
            transform: translate(-50%, -60%); /* Adjust for content group centering */
            left: 50%;
            transform: translateX(-50%);
            color: white;
            font-size: 22px;  /* Updated to match generator */
            font-weight: bold;
            background: rgba(40, 40, 60, 0.8);
            padding: 4px 8px;
            border: 1px solid rgba(60, 60, 80, 0.8);
            border-radius: 4px;
            text-shadow: 0 0 10px #ffd700;
            animation: textGlow 2s ease-in-out infinite;
        }
        
        @keyframes textGlow {
            0%, 100% { text-shadow: 0 0 10px #ffd700; }
            50% { text-shadow: 0 0 20px #ffd700, 0 0 30px #ffd700; }
        }
        
        .price {
            position: absolute;
            top: 30px;
            right: 20px;
            color: #00ff7f;
            font-size: 20px;
            font-weight: bold;
            background: rgba(0, 100, 0, 0.8);
            padding: 2px 6px;
            border: 1px solid rgba(0, 150, 0, 0.8);
            border-radius: 4px;
            animation: pricePulse 2s ease-in-out infinite;
        }
        
        @keyframes pricePulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        
        .logos {
            position: absolute;
            top: 50%;  /* Center with main text */
            left: 50%;
            transform: translate(-50%, 25%); /* Position below main text */
            display: flex;
            gap: 6px;     /* Reduced gap to match generator */
            align-items: center;
        }
        
        .logo {
            height: 16px;  /* Reduced height to match generator */
            background: white;
            padding: 2px 4px;  /* Reduced padding */
            font-size: 9px;    /* Slightly smaller font */
            font-weight: bold;
            border-radius: 2px;
        }
        
        .stats {
            position: absolute;
            top: 50%;  /* Perfect center */
            left: 50%;
            transform: translate(-50%, -50%); /* Perfect centering */
            display: flex;
            align-items: center;
            gap: 20px;
            width: 100%;
            justify-content: space-between;
            padding: 0 80px;  /* Add padding for proper spacing */
        }
        
        .traffic {
            color: #87ceeb;
            font-size: 18px;  /* Increased as main element */
            font-weight: bold;
            background: rgba(0, 40, 60, 0.8);
            padding: 2px 6px;
            border: 1px solid rgba(0, 70, 100, 0.8);
            border-radius: 4px;
            order: 1;  /* Center position */
        }
        
        .dr {
            color: #ffd700;
            font-size: 16px;  /* Slightly smaller as supporting element */
            font-weight: bold;
            background: rgba(60, 40, 0, 0.8);
            padding: 2px 6px;
            border: 1px solid rgba(100, 70, 0, 0.8);
            border-radius: 4px;
            order: 2;  /* Right position */
        }
        
        .authority {
            position: absolute;
            top: 50%;  /* Center with other content */
            left: 50%;
            transform: translate(-50%, 35%); /* Position below traffic in centered group */
            color: #ff69b4;
            font-size: 14px;  /* Slightly smaller for balance */
            font-weight: bold;
            background: rgba(40, 0, 40, 0.8);
            padding: 2px 8px;
            border: 1px solid rgba(80, 0, 80, 0.8);
            border-radius: 4px;
            animation: authorityPulse 2.5s ease-in-out infinite;
        }
        
        @keyframes authorityPulse {
            0%, 100% { transform: translate(-50%, 35%) scale(1); }
            50% { transform: translate(-50%, 35%) scale(1.05); }
        }
        
        .bolt {
            color: #ffd700;
            font-size: 20px;
            animation: boltBounce 1s ease-in-out infinite;
        }
        
        @keyframes boltBounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-3px); }
        }
        
        .info {
            margin-top: 30px;
            color: white;
            text-align: center;
        }
        
        .info h2 {
            color: #ffd700;
            margin: 0 0 10px 0;
        }
        
        .info p {
            margin: 5px 0;
            color: #ccc;
        }
        
        .banner-container:hover {
            transform: scale(1.02);
            transition: transform 0.3s ease;
        }
    </style>
</head>
<body>
    <div class="banner-container">
        <div class="banner-content">
            <!-- Slide 1: Niche Editorial Links -->
            <div class="slide">
                <div class="brand">Prwire.co</div>
                <div class="main-text">Niche Editorial Links</div>
                <div class="price">Only $10</div>
                <div class="logos">
                    <div class="logo">FORBES</div>
                    <div class="logo">YAHOO</div>
                    <div class="logo">AP</div>
                    <div class="logo">BBC</div>
                    <div class="logo">INSIDER</div>
                </div>
            </div>
            
            <!-- Slide 2: Statistics -->
            <div class="slide">
                <div class="brand">Prwire.co</div>
                <div class="stats">
                    <div class="dr">DR 92</div>
                    <div class="bolt">⚡</div>
                    <div class="traffic">Traffic Upto 327 Million</div>
                </div>
                <div class="authority">Increase Authority • Increase Rank</div>
            </div>
        </div>
    </div>
    
    <div class="info">
        <h2>Prwire.co - BHW Animated Banner</h2>
        <p>BlackHat World themed design with enhanced visibility</p>
        <p>Two-slide format: 3 seconds per slide</p>
        <p>Professional BHW styling with strong contrast</p>
        <p>Optimized for maximum text visibility</p>
    </div>
</body>
</html>'''

if __name__ == "__main__":
    generator = AnimatedBHWBannerGenerator()
    generator.generate_banner()
