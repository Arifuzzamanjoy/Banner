#!/usr/bin/env python3
"""
Logo Extractor and Cosmic Banner Creator
Extracts logos from screenshots and creates animated cosmic web banner
"""

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os
import glob
from skimage import measure, morphology
from skimage.color import rgb2gray
from skimage.filters import threshold_otsu
import matplotlib.pyplot as plt

class LogoExtractor:
    def __init__(self, screenshots_dir):
        self.screenshots_dir = screenshots_dir
        self.logos_output_dir = os.path.join(os.path.dirname(screenshots_dir), 'extracted_logos')
        os.makedirs(self.logos_output_dir, exist_ok=True)
        
        # Target logos to extract
        self.target_logos = ['Forbes', 'Yahoo', 'Apnews', 'HT', 'BBC', 'MSN']
        
    def extract_logos_from_screenshot(self, image_path):
        """Extract logo regions from a screenshot"""
        print(f"Processing: {image_path}")
        
        # Load image
        img = cv2.imread(image_path)
        if img is None:
            print(f"Could not load image: {image_path}")
            return []
        
        # Convert to RGB
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Find contours for logo regions
        # Apply edge detection
        edges = cv2.Canny(gray, 50, 150)
        
        # Find contours
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        extracted_logos = []
        
        # Filter contours by size and aspect ratio
        height, width = img_rgb.shape[:2]
        min_area = (width * height) * 0.001  # Minimum 0.1% of image
        max_area = (width * height) * 0.1    # Maximum 10% of image
        
        for i, contour in enumerate(contours):
            area = cv2.contourArea(contour)
            
            if min_area < area < max_area:
                # Get bounding rectangle
                x, y, w, h = cv2.boundingRect(contour)
                
                # Check aspect ratio (logos are usually rectangular)
                aspect_ratio = w / h
                if 0.5 < aspect_ratio < 4.0 and w > 50 and h > 20:
                    # Extract the logo region
                    logo_region = img_rgb[y:y+h, x:x+w]
                    
                    # Add some padding
                    padding = 10
                    y_start = max(0, y - padding)
                    y_end = min(height, y + h + padding)
                    x_start = max(0, x - padding)
                    x_end = min(width, x + w + padding)
                    
                    logo_with_padding = img_rgb[y_start:y_end, x_start:x_end]
                    extracted_logos.append(logo_with_padding)
        
        return extracted_logos
    
    def clean_and_save_logos(self):
        """Process all screenshots and extract logos"""
        screenshot_files = glob.glob(os.path.join(self.screenshots_dir, "*.png"))
        
        all_logos = []
        
        for screenshot in screenshot_files:
            logos = self.extract_logos_from_screenshot(screenshot)
            all_logos.extend(logos)
        
        print(f"Extracted {len(all_logos)} potential logo regions")
        
        # Save extracted logos
        for i, logo in enumerate(all_logos):
            logo_pil = Image.fromarray(logo)
            logo_path = os.path.join(self.logos_output_dir, f"logo_{i+1}.png")
            logo_pil.save(logo_path)
            print(f"Saved: {logo_path}")
        
        return all_logos


class CosmicBannerCreator:
    def __init__(self, output_dir):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
    def create_cosmic_background(self, width=1200, height=400):
        """Create a cosmic space background"""
        # Create base gradient
        img = Image.new('RGB', (width, height), (0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Create cosmic gradient
        for y in range(height):
            # Dark blue to purple gradient
            r = int(20 + (y / height) * 50)
            g = int(10 + (y / height) * 30)
            b = int(50 + (y / height) * 100)
            color = (r, g, b)
            draw.line([(0, y), (width, y)], fill=color)
        
        # Add stars
        np.random.seed(42)
        for _ in range(200):
            x = np.random.randint(0, width)
            y = np.random.randint(0, height)
            size = np.random.randint(1, 4)
            brightness = np.random.randint(150, 255)
            star_color = (brightness, brightness, brightness)
            draw.ellipse([x, y, x+size, y+size], fill=star_color)
        
        # Add nebula effect
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        overlay_draw = ImageDraw.Draw(overlay)
        
        # Add some colorful nebula clouds
        for _ in range(10):
            x = np.random.randint(-50, width + 50)
            y = np.random.randint(-50, height + 50)
            size = np.random.randint(100, 300)
            
            # Random cosmic colors
            colors = [(138, 43, 226, 30), (75, 0, 130, 25), (72, 61, 139, 20), (123, 104, 238, 35)]
            color = colors[np.random.randint(0, len(colors))]
            
            overlay_draw.ellipse([x, y, x+size, y+size], fill=color)
        
        # Blur the overlay for soft nebula effect
        overlay = overlay.filter(ImageFilter.GaussianBlur(radius=20))
        
        # Composite the overlay
        img = Image.alpha_composite(img.convert('RGBA'), overlay).convert('RGB')
        
        return img
    
    def add_glowing_text(self, img, text, position, font_size=48, color=(255, 255, 255)):
        """Add glowing text effect"""
        draw = ImageDraw.Draw(img)
        
        try:
            # Try to use a nice font
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
        except:
            font = ImageFont.load_default()
        
        x, y = position
        
        # Create glow effect by drawing text multiple times with different opacities
        glow_colors = [
            (color[0], color[1], color[2], 50),
            (color[0], color[1], color[2], 80),
            (color[0], color[1], color[2], 120),
        ]
        
        # Draw glow
        for i, glow_color in enumerate(glow_colors):
            offset = 3 - i
            glow_img = Image.new('RGBA', img.size, (0, 0, 0, 0))
            glow_draw = ImageDraw.Draw(glow_img)
            
            # Draw text with glow
            for dx in range(-offset, offset + 1):
                for dy in range(-offset, offset + 1):
                    if dx != 0 or dy != 0:
                        glow_draw.text((x + dx, y + dy), text, font=font, fill=glow_color)
            
            # Blur the glow
            glow_img = glow_img.filter(ImageFilter.GaussianBlur(radius=2))
            img = Image.alpha_composite(img.convert('RGBA'), glow_img).convert('RGB')
        
        # Draw main text
        draw = ImageDraw.Draw(img)
        draw.text((x, y), text, font=font, fill=color)
        
        return img
    
    def create_logo_placeholder(self, width=120, height=60, text="LOGO"):
        """Create a placeholder logo with cosmic styling"""
        logo = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(logo)
        
        # Add border with cosmic colors
        border_color = (138, 43, 226, 200)
        draw.rectangle([2, 2, width-2, height-2], outline=border_color, width=2)
        
        # Add background
        bg_color = (25, 25, 50, 180)
        draw.rectangle([4, 4, width-4, height-4], fill=bg_color)
        
        # Add text
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
        except:
            font = ImageFont.load_default()
        
        # Center text
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        draw.text((x, y), text, font=font, fill=(255, 255, 255, 255))
        
        return logo
    
    def create_banner(self):
        """Create the main cosmic banner"""
        width, height = 1200, 400
        
        # Create cosmic background
        banner = self.create_cosmic_background(width, height)
        
        # Add main title
        banner = self.add_glowing_text(
            banner, 
            "Prwire.co", 
            (50, 30), 
            font_size=64, 
            color=(255, 215, 0)  # Gold color
        )
        
        # Add price
        banner = self.add_glowing_text(
            banner, 
            "Only $10", 
            (50, 110), 
            font_size=42, 
            color=(0, 255, 127)  # Spring green
        )
        
        # Add description
        banner = self.add_glowing_text(
            banner, 
            "Niche Editorial Links from Popular Sites", 
            (50, 160), 
            font_size=28, 
            color=(255, 255, 255)
        )
        
        # Add metrics
        banner = self.add_glowing_text(
            banner, 
            "DR 92⚡ Traffic Upto 327 Million", 
            (50, 200), 
            font_size=24, 
            color=(255, 69, 0)  # Red orange
        )
        
        # Add benefit
        banner = self.add_glowing_text(
            banner, 
            "Increase Authority - Increase Rank", 
            (50, 240), 
            font_size=24, 
            color=(186, 85, 211)  # Medium orchid
        )
        
        # Add logo section
        logos_y = 290
        logo_x_start = 50
        logo_spacing = 140
        
        # Create placeholder logos for each brand
        brands = ['Forbes', 'Yahoo', 'Apnews', 'HT', 'BBC', 'MSN']
        
        for i, brand in enumerate(brands):
            x_pos = logo_x_start + (i * logo_spacing)
            if x_pos + 120 > width:  # Wrap to next line if needed
                x_pos = logo_x_start + ((i % 3) * logo_spacing)
                y_pos = logos_y + 80
            else:
                y_pos = logos_y
            
            # Create logo placeholder
            logo_placeholder = self.create_logo_placeholder(120, 60, brand)
            
            # Add glow effect to logo
            banner_rgba = banner.convert('RGBA')
            banner_rgba.paste(logo_placeholder, (x_pos, y_pos), logo_placeholder)
            banner = banner_rgba.convert('RGB')
        
        # Save the banner
        banner_path = os.path.join(self.output_dir, 'cosmic_banner.png')
        banner.save(banner_path, 'PNG', quality=95)
        print(f"Cosmic banner saved: {banner_path}")
        
        return banner_path
    
    def create_animated_banner_html(self, banner_path):
        """Create HTML with CSS animations for the banner"""
        html_content = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Prwire.co - Cosmic Banner</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
        
        body {
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #0c0c0c, #1a0033, #000000);
            font-family: 'Orbitron', monospace;
            overflow-x: auto;
        }
        
        .banner-container {
            position: relative;
            width: 1200px;
            height: 400px;
            margin: 0 auto;
            background: linear-gradient(135deg, 
                #000000 0%, 
                #1a0033 25%, 
                #330066 50%, 
                #660099 75%, 
                #000000 100%);
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 
                0 0 50px rgba(138, 43, 226, 0.5),
                inset 0 0 100px rgba(255, 255, 255, 0.1);
            animation: cosmic-pulse 4s ease-in-out infinite alternate;
        }
        
        @keyframes cosmic-pulse {
            0% { box-shadow: 0 0 50px rgba(138, 43, 226, 0.3), inset 0 0 100px rgba(255, 255, 255, 0.1); }
            100% { box-shadow: 0 0 80px rgba(138, 43, 226, 0.8), inset 0 0 120px rgba(255, 255, 255, 0.2); }
        }
        
        .stars {
            position: absolute;
            width: 100%;
            height: 100%;
            background-image: 
                radial-gradient(2px 2px at 20px 30px, white, transparent),
                radial-gradient(2px 2px at 40px 70px, white, transparent),
                radial-gradient(1px 1px at 90px 40px, white, transparent),
                radial-gradient(1px 1px at 130px 80px, white, transparent),
                radial-gradient(2px 2px at 160px 30px, white, transparent);
            background-repeat: repeat;
            background-size: 200px 100px;
            animation: twinkle 3s ease-in-out infinite alternate;
        }
        
        @keyframes twinkle {
            0% { opacity: 0.7; }
            100% { opacity: 1; }
        }
        
        .content {
            position: relative;
            z-index: 10;
            padding: 30px 50px;
            height: 100%;
            box-sizing: border-box;
        }
        
        .title {
            font-size: 64px;
            font-weight: 900;
            color: #FFD700;
            text-shadow: 
                0 0 10px #FFD700,
                0 0 20px #FFD700,
                0 0 30px #FFD700;
            margin-bottom: 10px;
            animation: glow-title 2s ease-in-out infinite alternate;
        }
        
        @keyframes glow-title {
            0% { 
                text-shadow: 
                    0 0 10px #FFD700,
                    0 0 20px #FFD700,
                    0 0 30px #FFD700;
            }
            100% { 
                text-shadow: 
                    0 0 20px #FFD700,
                    0 0 30px #FFD700,
                    0 0 40px #FFD700,
                    0 0 50px #FFA500;
            }
        }
        
        .price {
            font-size: 42px;
            font-weight: 700;
            color: #00FF7F;
            text-shadow: 0 0 15px #00FF7F;
            margin-bottom: 15px;
            animation: pulse-price 1.5s ease-in-out infinite;
        }
        
        @keyframes pulse-price {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }
        
        .description {
            font-size: 28px;
            color: white;
            text-shadow: 0 0 10px rgba(255, 255, 255, 0.8);
            margin-bottom: 15px;
            animation: fade-in-out 3s ease-in-out infinite;
        }
        
        .metrics {
            font-size: 24px;
            color: #FF4500;
            text-shadow: 0 0 10px #FF4500;
            margin-bottom: 15px;
            font-weight: 700;
        }
        
        .benefit {
            font-size: 24px;
            color: #BA55D3;
            text-shadow: 0 0 10px #BA55D3;
            margin-bottom: 20px;
        }
        
        .logos-container {
            display: flex;
            flex-wrap: wrap;
            gap: 20px;
            margin-top: 20px;
        }
        
        .logo {
            width: 120px;
            height: 60px;
            background: linear-gradient(45deg, rgba(138, 43, 226, 0.3), rgba(25, 25, 50, 0.8));
            border: 2px solid rgba(138, 43, 226, 0.8);
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
            font-size: 16px;
            text-shadow: 0 0 5px rgba(255, 255, 255, 0.8);
            animation: logo-float 3s ease-in-out infinite;
            transition: all 0.3s ease;
        }
        
        .logo:nth-child(1) { animation-delay: 0s; }
        .logo:nth-child(2) { animation-delay: 0.5s; }
        .logo:nth-child(3) { animation-delay: 1s; }
        .logo:nth-child(4) { animation-delay: 1.5s; }
        .logo:nth-child(5) { animation-delay: 2s; }
        .logo:nth-child(6) { animation-delay: 2.5s; }
        
        @keyframes logo-float {
            0%, 100% { 
                transform: translateY(0px) scale(1);
                box-shadow: 0 0 10px rgba(138, 43, 226, 0.5);
            }
            50% { 
                transform: translateY(-10px) scale(1.05);
                box-shadow: 0 0 20px rgba(138, 43, 226, 0.8);
            }
        }
        
        .logo:hover {
            transform: scale(1.1) !important;
            box-shadow: 0 0 25px rgba(138, 43, 226, 1) !important;
        }
        
        @keyframes fade-in-out {
            0%, 100% { opacity: 0.8; }
            50% { opacity: 1; }
        }
        
        .cosmic-particle {
            position: absolute;
            width: 3px;
            height: 3px;
            background: radial-gradient(circle, #fff, transparent);
            border-radius: 50%;
            animation: float-particles 6s linear infinite;
        }
        
        @keyframes float-particles {
            0% {
                transform: translateY(100vh) translateX(0px);
                opacity: 0;
            }
            10% {
                opacity: 1;
            }
            90% {
                opacity: 1;
            }
            100% {
                transform: translateY(-100px) translateX(100px);
                opacity: 0;
            }
        }
        
        /* Responsive design */
        @media (max-width: 1250px) {
            .banner-container {
                width: 95%;
                height: auto;
                min-height: 400px;
            }
            
            .title { font-size: 48px; }
            .price { font-size: 32px; }
            .description { font-size: 22px; }
            .metrics, .benefit { font-size: 18px; }
            
            .logos-container {
                justify-content: center;
            }
        }
    </style>
</head>
<body>
    <div class="banner-container">
        <div class="stars"></div>
        
        <div class="content">
            <div class="title">Prwire.co</div>
            <div class="price">Only $10</div>
            <div class="description">Niche Editorial Links from Popular Sites</div>
            <div class="metrics">DR 92⚡ Traffic Upto 327 Million</div>
            <div class="benefit">Increase Authority - Increase Rank</div>
            
            <div class="logos-container">
                <div class="logo">Forbes</div>
                <div class="logo">Yahoo</div>
                <div class="logo">Apnews</div>
                <div class="logo">HT</div>
                <div class="logo">BBC</div>
                <div class="logo">MSN</div>
            </div>
        </div>
        
        <!-- Floating particles -->
        <div class="cosmic-particle" style="left: 10%; animation-delay: 0s;"></div>
        <div class="cosmic-particle" style="left: 20%; animation-delay: 1s;"></div>
        <div class="cosmic-particle" style="left: 30%; animation-delay: 2s;"></div>
        <div class="cosmic-particle" style="left: 40%; animation-delay: 3s;"></div>
        <div class="cosmic-particle" style="left: 50%; animation-delay: 4s;"></div>
        <div class="cosmic-particle" style="left: 60%; animation-delay: 5s;"></div>
        <div class="cosmic-particle" style="left: 70%; animation-delay: 1.5s;"></div>
        <div class="cosmic-particle" style="left: 80%; animation-delay: 2.5s;"></div>
        <div class="cosmic-particle" style="left: 90%; animation-delay: 3.5s;"></div>
    </div>
    
    <script>
        // Add dynamic starfield effect
        function createStarField() {
            const banner = document.querySelector('.banner-container');
            
            for (let i = 0; i < 50; i++) {
                const star = document.createElement('div');
                star.className = 'cosmic-particle';
                star.style.left = Math.random() * 100 + '%';
                star.style.animationDelay = Math.random() * 6 + 's';
                star.style.animationDuration = (Math.random() * 3 + 3) + 's';
                banner.appendChild(star);
            }
        }
        
        // Initialize starfield
        createStarField();
        
        // Add click effects to logos
        document.querySelectorAll('.logo').forEach(logo => {
            logo.addEventListener('click', function() {
                this.style.animation = 'none';
                setTimeout(() => {
                    this.style.animation = '';
                }, 100);
            });
        });
    </script>
</body>
</html>
        '''
        
        html_path = os.path.join(self.output_dir, 'cosmic_banner.html')
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"Animated HTML banner saved: {html_path}")
        return html_path


def main():
    # Set up paths
    screenshots_dir = "/root/scap/Banner/logos"
    output_dir = "/root/scap/Banner/banner_project"
    
    print("🚀 Starting Logo Extraction and Cosmic Banner Creation...")
    
    # Extract logos from screenshots
    print("\n📸 Extracting logos from screenshots...")
    extractor = LogoExtractor(screenshots_dir)
    logos = extractor.clean_and_save_logos()
    
    # Create cosmic banner
    print("\n🌌 Creating cosmic banner...")
    banner_creator = CosmicBannerCreator(output_dir)
    banner_path = banner_creator.create_banner()
    
    # Create animated HTML version
    print("\n✨ Creating animated HTML banner...")
    html_path = banner_creator.create_animated_banner_html(banner_path)
    
    print(f"\n🎉 Complete! Files created:")
    print(f"   Static Banner: {banner_path}")
    print(f"   Animated HTML: {html_path}")
    print(f"   Extracted Logos: {extractor.logos_output_dir}")
    
    return banner_path, html_path

if __name__ == "__main__":
    main()
