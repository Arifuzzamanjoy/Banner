#!/usr/bin/env python3
"""
Cosmic Banner Generator with Generated Company Logos
Creates a professional 728x90 banner using programmatically generated logos
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
import math

class CosmicBannerGenerator:
    def __init__(self, logo_dir="generated_logos"):
        self.logo_dir = logo_dir
        self.banner_width = 728
        self.banner_height = 90
        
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

    def create_cosmic_background(self):
        """Create cosmic gradient background with stars"""
        img = Image.new('RGB', (self.banner_width, self.banner_height), '#0f0f23')
        draw = ImageDraw.Draw(img)
        
        # Create gradient
        for y in range(self.banner_height):
            # Cosmic gradient: deep space to purple
            ratio = y / self.banner_height
            r = int(15 + ratio * 60)   # 15 -> 75
            g = int(15 + ratio * 20)   # 15 -> 35  
            b = int(35 + ratio * 120)  # 35 -> 155
            
            color = (r, g, b)
            draw.line([(0, y), (self.banner_width, y)], fill=color)
        
        # Add stars
        import random
        random.seed(42)  # Consistent stars
        for _ in range(50):
            x = random.randint(0, self.banner_width)
            y = random.randint(0, self.banner_height)
            size = random.randint(1, 3)
            brightness = random.randint(150, 255)
            
            # Draw star
            draw.ellipse([x-size//2, y-size//2, x+size//2, y+size//2], 
                        fill=(brightness, brightness, brightness))
            
            # Add glow
            if size > 1:
                glow_size = size + 2
                glow_brightness = brightness // 3
                draw.ellipse([x-glow_size//2, y-glow_size//2, x+glow_size//2, y+glow_size//2], 
                            fill=(glow_brightness, glow_brightness, glow_brightness))
        
        return img

    def add_glow_effect(self, img, color=(138, 43, 226), blur_radius=3):
        """Add glow effect to the banner"""
        # Create glow layer
        glow = Image.new('RGBA', img.size, (0, 0, 0, 0))
        glow_draw = ImageDraw.Draw(glow)
        
        # Draw border for glow
        border_width = 2
        glow_draw.rectangle([border_width, border_width, 
                           img.width - border_width, img.height - border_width], 
                          outline=color + (100,), width=border_width)
        
        # Blur the glow
        glow = glow.filter(ImageFilter.GaussianBlur(blur_radius))
        
        # Combine with original
        result = Image.new('RGBA', img.size, (0, 0, 0, 0))
        result.paste(glow, (0, 0))
        result.paste(img, (0, 0))
        
        return result.convert('RGB')

    def load_and_resize_logo(self, logo_name, target_height=24):
        """Load and resize a generated logo"""
        logo_path = os.path.join(self.logo_dir, f"{logo_name}_logo.png")
        
        try:
            logo = Image.open(logo_path)
            
            # Calculate new width maintaining aspect ratio
            aspect_ratio = logo.width / logo.height
            new_width = int(target_height * aspect_ratio)
            
            # Resize logo
            logo = logo.resize((new_width, target_height), Image.Resampling.LANCZOS)
            
            return logo
            
        except Exception as e:
            print(f"Could not load logo {logo_name}: {e}")
            # Create a fallback text logo
            fallback = Image.new('RGB', (60, target_height), 'white')
            draw = ImageDraw.Draw(fallback)
            font = self.get_font(12, bold=True)
            
            # Center text
            text = logo_name.upper()
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            x = (60 - text_width) // 2
            y = (target_height - text_height) // 2
            
            draw.text((x, y), text, fill='black', font=font)
            return fallback

    def create_cosmic_banner(self):
        """Create the complete cosmic banner"""
        # Create background
        banner = self.create_cosmic_background()
        draw = ImageDraw.Draw(banner)
        
        # Define sections
        left_section_width = 140
        right_section_width = 120
        center_section_width = self.banner_width - left_section_width - right_section_width - 24  # 24px for padding
        
        padding = 8
        current_x = padding
        
        # LEFT SECTION - Business Info
        # Company name
        company_font = self.get_font(16, bold=True)
        draw.text((current_x, padding), "Prwire.co", fill='#ffd700', font=company_font)
        
        # Price
        price_font = self.get_font(14, bold=True)
        draw.text((current_x, padding + 18), "Only $10", fill='#00ff7f', font=price_font)
        
        # Description
        desc_font = self.get_font(9)
        desc_lines = ["Editorial Links", "from Popular", "Sites"]
        for i, line in enumerate(desc_lines):
            draw.text((current_x, padding + 38 + i * 10), line, fill='#e5e7eb', font=desc_font)
        
        current_x += left_section_width + 12
        
        # CENTER SECTION - Media Outlets
        center_y = 10
        
        # Title
        title_font = self.get_font(11, bold=True)
        title_text = "Premium Media Outlets"
        title_bbox = draw.textbbox((0, 0), title_text, font=title_font)
        title_width = title_bbox[2] - title_bbox[0]
        title_x = current_x + (center_section_width - title_width) // 2
        draw.text((title_x, center_y), title_text, fill='#d1d5db', font=title_font)
        
        # Logo section
        logo_y = center_y + 16
        logo_height = 24
        
        # Load logos
        logo_names = ['forbes', 'yahoo', 'ap', 'ht', 'bbc', 'insider']
        logos = []
        
        for name in logo_names:
            logo = self.load_and_resize_logo(name, logo_height)
            logos.append(logo)
        
        # Calculate total width needed
        total_logo_width = sum(logo.width for logo in logos)
        logo_spacing = 4
        total_spacing = logo_spacing * (len(logos) - 1)
        total_width = total_logo_width + total_spacing
        
        # Center logos horizontally
        logo_start_x = current_x + (center_section_width - total_width) // 2
        logo_x = logo_start_x
        
        # Place logos
        for logo in logos:
            banner.paste(logo, (logo_x, logo_y))
            logo_x += logo.width + logo_spacing
        
        current_x += center_section_width + 12
        
        # RIGHT SECTION - Stats
        stats_y = 15
        stat_width = (right_section_width - 16) // 3  # 3 stats with spacing
        
        # DR 92
        dr_font = self.get_font(10, bold=True)
        draw.text((current_x, stats_y), "DR 92", fill='#ffd700', font=dr_font)
        bolt_font = self.get_font(14, bold=True)
        draw.text((current_x + 5, stats_y + 12), "⚡", fill='#ffd700', font=bolt_font)
        
        # Traffic
        traffic_x = current_x + stat_width
        traffic_font = self.get_font(12, bold=True)
        draw.text((traffic_x, stats_y), "327M", fill='#00ff7f', font=traffic_font)
        traffic_desc_font = self.get_font(10)
        draw.text((traffic_x, stats_y + 14), "Traffic", fill='#e5e7eb', font=traffic_desc_font)
        draw.text((traffic_x, stats_y + 26), "Upto", fill='#e5e7eb', font=traffic_desc_font)
        
        # Rank Boost
        rank_x = current_x + 2 * stat_width
        arrow_font = self.get_font(14, bold=True)
        draw.text((rank_x, stats_y), "↑", fill='#ff4500', font=arrow_font)
        rank_desc_font = self.get_font(10)
        draw.text((rank_x, stats_y + 16), "Rank", fill='#e5e7eb', font=rank_desc_font)
        draw.text((rank_x, stats_y + 28), "Boost", fill='#e5e7eb', font=rank_desc_font)
        
        # Add glow effect
        banner = self.add_glow_effect(banner)
        
        return banner

    def save_banner(self, filename="cosmic_banner_with_generated_logos.png"):
        """Generate and save the banner"""
        banner = self.create_cosmic_banner()
        banner.save(filename, 'PNG', quality=95)
        return filename

def main():
    print("🚀 Creating Cosmic Banner with Generated Logos...")
    
    generator = CosmicBannerGenerator()
    
    # Check if logos exist
    if not os.path.exists(generator.logo_dir):
        print(f"❌ Logo directory {generator.logo_dir} not found!")
        print("Please run company_logo_generator.py first.")
        return
    
    # Generate banner
    filename = generator.save_banner()
    print(f"✅ Created cosmic banner: {filename}")
    
    # Also create a showcase version
    showcase_filename = "banner_showcase.png"
    
    # Create a showcase with the banner and individual logos
    banner = Image.open(filename)
    
    # Load logo showcase if it exists
    showcase_path = os.path.join(generator.logo_dir, "logo_showcase.png")
    if os.path.exists(showcase_path):
        logo_showcase = Image.open(showcase_path)
        
        # Create combined showcase
        total_height = banner.height + 20 + logo_showcase.height
        total_width = max(banner.width, logo_showcase.width)
        
        combined = Image.new('RGB', (total_width, total_height), '#f8fafc')
        
        # Add banner at top
        banner_x = (total_width - banner.width) // 2
        combined.paste(banner, (banner_x, 10))
        
        # Add logo showcase below
        showcase_x = (total_width - logo_showcase.width) // 2
        combined.paste(logo_showcase, (showcase_x, banner.height + 20))
        
        combined.save(showcase_filename, 'PNG')
        print(f"🎨 Created banner showcase: {showcase_filename}")

if __name__ == "__main__":
    main()
