#!/usr/bin/env python3
"""
Simple Logo Cropper - Treats each screenshot as one logo with edge trimming
"""

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os
import glob

class SimpleLogoCropper:
    def __init__(self, screenshots_dir, output_dir):
        self.screenshots_dir = screenshots_dir
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
    def detect_content_bounds(self, img):
        """Detect the bounds of the actual content to crop edges"""
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Apply threshold to find content
        _, thresh = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY_INV)
        
        # Find contours
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            # If no contours found, return original bounds with small margin
            h, w = img.shape[:2]
            margin = min(w, h) // 20  # 5% margin
            return margin, margin, w - margin, h - margin
        
        # Get bounding box of all contours combined
        all_contours = np.vstack(contours)
        x, y, w, h = cv2.boundingRect(all_contours)
        
        # Add small padding
        padding = 10
        x = max(0, x - padding)
        y = max(0, y - padding)
        w = min(img.shape[1] - x, w + 2 * padding)
        h = min(img.shape[0] - y, h + 2 * padding)
        
        return x, y, x + w, y + h
    
    def smart_crop_screenshot(self, image_path):
        """Smart crop each screenshot as a single logo unit"""
        print(f"Processing: {os.path.basename(image_path)}")
        
        # Load image
        img = cv2.imread(image_path)
        if img is None:
            print(f"Could not load: {image_path}")
            return None
        
        original_height, original_width = img.shape[:2]
        print(f"Original size: {original_width}x{original_height}")
        
        # Method 1: Auto-detect content bounds
        x1, y1, x2, y2 = self.detect_content_bounds(img)
        auto_crop = img[y1:y2, x1:x2]
        
        # Method 2: Smart edge trimming (remove likely empty borders)
        # Trim 5% from each edge by default, but check if content exists there
        trim_percent = 0.05
        trim_x = int(original_width * trim_percent)
        trim_y = int(original_height * trim_percent)
        
        # Conservative crop - trim just edges
        conservative_crop = img[trim_y:original_height-trim_y, trim_x:original_width-trim_x]
        
        # Method 3: Center-focused crop for logo-like content
        # Assume logo is in center 80% of image
        center_margin = 0.1
        center_x1 = int(original_width * center_margin)
        center_y1 = int(original_height * center_margin)
        center_x2 = int(original_width * (1 - center_margin))
        center_y2 = int(original_height * (1 - center_margin))
        center_crop = img[center_y1:center_y2, center_x1:center_x2]
        
        return {
            'auto': auto_crop,
            'conservative': conservative_crop,
            'center': center_crop,
            'original': img
        }
    
    def process_all_screenshots(self):
        """Process all screenshots and create multiple crop versions"""
        screenshot_files = glob.glob(os.path.join(self.screenshots_dir, "*.png"))
        
        # Brand mapping for better naming
        brand_names = {
            0: 'Forbes',
            1: 'Yahoo', 
            2: 'Apnews',
            3: 'HT',
            4: 'BBC',
            5: 'MSN',
            6: 'Additional'
        }
        
        processed_logos = {}
        
        for i, screenshot in enumerate(screenshot_files):
            brand_name = brand_names.get(i, f'Logo_{i+1}')
            print(f"\n--- Processing {brand_name} ---")
            
            crops = self.smart_crop_screenshot(screenshot)
            if crops:
                processed_logos[brand_name] = {}
                
                # Save different crop versions
                for crop_type, crop_img in crops.items():
                    if crop_img is not None and crop_img.size > 0:
                        filename = f"{brand_name.lower()}_{crop_type}.png"
                        filepath = os.path.join(self.output_dir, filename)
                        cv2.imwrite(filepath, crop_img)
                        processed_logos[brand_name][crop_type] = filepath
                        
                        h, w = crop_img.shape[:2]
                        print(f"  {crop_type}: {w}x{h} -> {filename}")
        
        return processed_logos

class EnhancedCosmicBanner:
    def __init__(self, output_dir, logo_dict):
        self.output_dir = output_dir
        self.logo_dict = logo_dict
        os.makedirs(output_dir, exist_ok=True)
        
    def load_and_resize_logo(self, logo_path, target_width=120, target_height=60):
        """Load and resize a logo to fit banner"""
        try:
            # Load with PIL for better quality
            logo_pil = Image.open(logo_path)
            
            # Convert to RGBA for transparency support
            if logo_pil.mode != 'RGBA':
                logo_pil = logo_pil.convert('RGBA')
            
            # Calculate aspect ratio
            original_width, original_height = logo_pil.size
            aspect_ratio = original_width / original_height
            
            # Resize maintaining aspect ratio
            if aspect_ratio > target_width / target_height:
                # Logo is wider
                new_width = target_width
                new_height = int(target_width / aspect_ratio)
            else:
                # Logo is taller
                new_height = target_height
                new_width = int(target_height * aspect_ratio)
            
            # Resize with high quality
            logo_resized = logo_pil.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Create a canvas of target size
            canvas = Image.new('RGBA', (target_width, target_height), (0, 0, 0, 0))
            
            # Center the logo on canvas
            x_offset = (target_width - new_width) // 2
            y_offset = (target_height - new_height) // 2
            canvas.paste(logo_resized, (x_offset, y_offset), logo_resized)
            
            return canvas
            
        except Exception as e:
            print(f"Error loading logo {logo_path}: {e}")
            return self.create_placeholder_logo(target_width, target_height, "LOGO")
    
    def create_placeholder_logo(self, width=120, height=60, text="LOGO"):
        """Create a placeholder logo if real logo fails to load"""
        logo = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(logo)
        
        # Add border
        border_color = (138, 43, 226, 200)
        draw.rectangle([2, 2, width-2, height-2], outline=border_color, width=2)
        
        # Add background
        bg_color = (25, 25, 50, 180)
        draw.rectangle([4, 4, width-4, height-4], fill=bg_color)
        
        # Add text
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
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
    
    def create_cosmic_background(self, width=1200, height=400):
        """Create an enhanced cosmic background"""
        # Create base gradient
        img = Image.new('RGB', (width, height), (0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Multi-layer cosmic gradient
        for y in range(height):
            progress = y / height
            
            # Layer 1: Deep space
            r1 = int(10 + progress * 30)
            g1 = int(5 + progress * 20)
            b1 = int(40 + progress * 80)
            
            # Layer 2: Nebula colors
            r2 = int(30 + np.sin(progress * np.pi * 2) * 20)
            g2 = int(10 + np.cos(progress * np.pi * 3) * 15)
            b2 = int(60 + np.sin(progress * np.pi * 1.5) * 40)
            
            # Blend layers
            r = min(255, (r1 + r2) // 2)
            g = min(255, (g1 + g2) // 2)
            b = min(255, (b1 + b2) // 2)
            
            color = (r, g, b)
            draw.line([(0, y), (width, y)], fill=color)
        
        # Enhanced starfield
        np.random.seed(42)
        
        # Large stars
        for _ in range(50):
            x = np.random.randint(0, width)
            y = np.random.randint(0, height)
            size = np.random.randint(2, 5)
            brightness = np.random.randint(200, 255)
            star_color = (brightness, brightness, brightness)
            draw.ellipse([x, y, x+size, y+size], fill=star_color)
        
        # Medium stars
        for _ in range(100):
            x = np.random.randint(0, width)
            y = np.random.randint(0, height)
            size = np.random.randint(1, 3)
            brightness = np.random.randint(150, 220)
            star_color = (brightness, brightness, brightness)
            draw.ellipse([x, y, x+size, y+size], fill=star_color)
        
        # Small stars
        for _ in range(200):
            x = np.random.randint(0, width)
            y = np.random.randint(0, height)
            brightness = np.random.randint(120, 200)
            star_color = (brightness, brightness, brightness)
            draw.point((x, y), fill=star_color)
        
        return img
    
    def add_enhanced_glow_text(self, img, text, position, font_size=48, color=(255, 255, 255)):
        """Add enhanced glowing text with multiple glow layers"""
        draw = ImageDraw.Draw(img)
        
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
        except:
            font = ImageFont.load_default()
        
        x, y = position
        
        # Create multiple glow layers for depth
        glow_layers = [
            (color[0], color[1], color[2], 20, 6),  # Outer glow
            (color[0], color[1], color[2], 40, 4),  # Mid glow  
            (color[0], color[1], color[2], 80, 2),  # Inner glow
        ]
        
        # Draw glow layers
        for r, g, b, alpha, offset in glow_layers:
            glow_img = Image.new('RGBA', img.size, (0, 0, 0, 0))
            glow_draw = ImageDraw.Draw(glow_img)
            
            # Draw text with offset in all directions
            for dx in range(-offset, offset + 1):
                for dy in range(-offset, offset + 1):
                    if dx != 0 or dy != 0:
                        glow_draw.text((x + dx, y + dy), text, font=font, fill=(r, g, b, alpha))
            
            # Blur the glow
            glow_img = glow_img.filter(ImageFilter.GaussianBlur(radius=offset//2))
            img = Image.alpha_composite(img.convert('RGBA'), glow_img).convert('RGB')
        
        # Draw main text
        draw = ImageDraw.Draw(img)
        draw.text((x, y), text, font=font, fill=color)
        
        return img
    
    def create_enhanced_banner_with_real_logos(self):
        """Create banner using the extracted real logos"""
        width, height = 1200, 400
        
        # Create enhanced cosmic background
        banner = self.create_cosmic_background(width, height)
        
        # Add main content with enhanced glow
        banner = self.add_enhanced_glow_text(
            banner, "Prwire.co", (50, 30), 
            font_size=64, color=(255, 215, 0)
        )
        
        banner = self.add_enhanced_glow_text(
            banner, "Only $10", (50, 110), 
            font_size=42, color=(0, 255, 127)
        )
        
        banner = self.add_enhanced_glow_text(
            banner, "Niche Editorial Links from Popular Sites", (50, 160), 
            font_size=28, color=(255, 255, 255)
        )
        
        banner = self.add_enhanced_glow_text(
            banner, "DR 92⚡ Traffic Upto 327 Million", (50, 200), 
            font_size=24, color=(255, 69, 0)
        )
        
        banner = self.add_enhanced_glow_text(
            banner, "Increase Authority - Increase Rank", (50, 240), 
            font_size=24, color=(186, 85, 211)
        )
        
        # Add real logos section
        logos_y = 290
        logo_x_start = 50
        logo_spacing = 140
        
        # Use the best available crop for each brand
        brands = ['Forbes', 'Yahoo', 'Apnews', 'HT', 'BBC', 'MSN']
        crop_preference = ['auto', 'conservative', 'center']  # Preference order
        
        banner_rgba = banner.convert('RGBA')
        
        for i, brand in enumerate(brands):
            x_pos = logo_x_start + (i * logo_spacing)
            if x_pos + 120 > width:  # Wrap to next line
                x_pos = logo_x_start + ((i - 3) * logo_spacing)
                y_pos = logos_y + 80
            else:
                y_pos = logos_y
            
            # Try to find the best logo crop for this brand
            logo_img = None
            if brand in self.logo_dict:
                for crop_type in crop_preference:
                    if crop_type in self.logo_dict[brand]:
                        logo_path = self.logo_dict[brand][crop_type]
                        logo_img = self.load_and_resize_logo(logo_path, 120, 60)
                        print(f"Using {crop_type} crop for {brand}")
                        break
            
            # Fallback to placeholder if no real logo found
            if logo_img is None:
                logo_img = self.create_placeholder_logo(120, 60, brand)
                print(f"Using placeholder for {brand}")
            
            # Add cosmic border effect to logo
            logo_with_border = Image.new('RGBA', (124, 64), (0, 0, 0, 0))
            draw_border = ImageDraw.Draw(logo_with_border)
            
            # Cosmic border
            draw_border.rectangle([0, 0, 123, 63], outline=(138, 43, 226, 180), width=2)
            draw_border.rectangle([1, 1, 122, 62], outline=(255, 255, 255, 100), width=1)
            
            # Paste logo centered
            logo_with_border.paste(logo_img, (2, 2), logo_img)
            
            # Add to banner
            banner_rgba.paste(logo_with_border, (x_pos, y_pos), logo_with_border)
        
        banner = banner_rgba.convert('RGB')
        
        # Save enhanced banner
        banner_path = os.path.join(self.output_dir, 'enhanced_cosmic_banner.png')
        banner.save(banner_path, 'PNG', quality=95)
        print(f"\nEnhanced cosmic banner with real logos saved: {banner_path}")
        
        return banner_path

def main():
    screenshots_dir = "/root/scap/Banner/logos"
    output_dir = "/root/scap/Banner/banner_project"
    
    print("🔧 Simple Logo Cropping - Treating each screenshot as one logo...")
    
    # Create logo cropper
    cropper = SimpleLogoCropper(screenshots_dir, os.path.join(output_dir, "cropped_logos"))
    
    # Process all screenshots with smart cropping
    logo_dict = cropper.process_all_screenshots()
    
    print(f"\n📊 Processed {len(logo_dict)} logo brands")
    for brand, crops in logo_dict.items():
        print(f"  {brand}: {len(crops)} crop variations")
    
    print("\n🌌 Creating enhanced banner with real extracted logos...")
    
    # Create enhanced banner with real logos
    banner_creator = EnhancedCosmicBanner(output_dir, logo_dict)
    enhanced_banner = banner_creator.create_enhanced_banner_with_real_logos()
    
    print("\n✅ Enhanced banner creation complete!")
    print(f"📁 Check: {output_dir}")
    print(f"🖼️ New banner: enhanced_cosmic_banner.png")

if __name__ == "__main__":
    main()
