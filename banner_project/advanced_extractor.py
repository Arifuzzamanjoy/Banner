#!/usr/bin/env python3
"""
Advanced Logo Extractor with OCR and Template Matching
"""

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os
import glob
import requests
from io import BytesIO
import base64

class AdvancedLogoExtractor:
    def __init__(self, screenshots_dir, output_dir):
        self.screenshots_dir = screenshots_dir
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
        # Brand colors for better detection
        self.brand_info = {
            'Forbes': {'colors': [(0, 94, 184), (255, 255, 255)], 'size_range': (80, 200)},
            'Yahoo': {'colors': [(67, 2, 151), (255, 255, 255)], 'size_range': (80, 180)},
            'BBC': {'colors': [(187, 18, 53), (255, 255, 255)], 'size_range': (60, 150)},
            'MSN': {'colors': [(0, 103, 184), (255, 255, 255)], 'size_range': (60, 150)},
        }
    
    def extract_text_regions(self, image_path):
        """Extract regions that likely contain text/logos using MSER"""
        img = cv2.imread(image_path)
        if img is None:
            return []
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Use MSER (Maximally Stable Extremal Regions) for text detection
        mser = cv2.MSER_create()
        regions, _ = mser.detectRegions(gray)
        
        # Convert regions to bounding boxes
        boxes = []
        for region in regions:
            if len(region) > 10:  # Filter small regions
                x, y, w, h = cv2.boundingRect(region)
                
                # Filter by size and aspect ratio
                aspect_ratio = w / h if h > 0 else 0
                area = w * h
                
                if (50 < w < 300 and 20 < h < 100 and 
                    0.5 < aspect_ratio < 8 and 
                    1000 < area < 50000):
                    boxes.append((x, y, w, h))
        
        # Remove overlapping boxes
        boxes = self.remove_overlapping_boxes(boxes)
        
        # Extract regions
        extracted_regions = []
        for x, y, w, h in boxes:
            # Add padding
            padding = 10
            x1 = max(0, x - padding)
            y1 = max(0, y - padding)
            x2 = min(img.shape[1], x + w + padding)
            y2 = min(img.shape[0], y + h + padding)
            
            region = img[y1:y2, x1:x2]
            if region.size > 0:
                extracted_regions.append(region)
        
        return extracted_regions
    
    def remove_overlapping_boxes(self, boxes, overlap_threshold=0.5):
        """Remove overlapping bounding boxes"""
        if len(boxes) == 0:
            return []
        
        # Sort by area (largest first)
        boxes = sorted(boxes, key=lambda x: x[2] * x[3], reverse=True)
        
        keep = []
        for box in boxes:
            x1, y1, w1, h1 = box
            
            should_keep = True
            for kept_box in keep:
                x2, y2, w2, h2 = kept_box
                
                # Calculate intersection
                ix1 = max(x1, x2)
                iy1 = max(y1, y2)
                ix2 = min(x1 + w1, x2 + w2)
                iy2 = min(y1 + h1, y2 + h2)
                
                if ix1 < ix2 and iy1 < iy2:
                    intersection = (ix2 - ix1) * (iy2 - iy1)
                    area1 = w1 * h1
                    overlap_ratio = intersection / area1
                    
                    if overlap_ratio > overlap_threshold:
                        should_keep = False
                        break
            
            if should_keep:
                keep.append(box)
        
        return keep
    
    def process_all_screenshots(self):
        """Process all screenshots and extract potential logos"""
        screenshot_files = glob.glob(os.path.join(self.screenshots_dir, "*.png"))
        
        all_regions = []
        for i, screenshot in enumerate(screenshot_files):
            print(f"Processing screenshot {i+1}/{len(screenshot_files)}: {os.path.basename(screenshot)}")
            regions = self.extract_text_regions(screenshot)
            
            # Save each region
            for j, region in enumerate(regions):
                region_path = os.path.join(self.output_dir, f"region_{i+1}_{j+1}.png")
                cv2.imwrite(region_path, region)
                all_regions.append(region_path)
        
        print(f"Extracted {len(all_regions)} potential logo regions")
        return all_regions

def create_banner_variations():
    """Create multiple banner variations"""
    output_dir = "/root/scap/Banner/banner_project"
    
    # Create a compact version
    create_compact_banner(output_dir)
    
    # Create a social media version
    create_social_banner(output_dir)

def create_compact_banner(output_dir):
    """Create a compact banner version"""
    width, height = 800, 250
    
    # Create background
    img = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(img)
    
    # Gradient background
    for y in range(height):
        r = int(10 + (y / height) * 40)
        g = int(5 + (y / height) * 20)
        b = int(30 + (y / height) * 70)
        color = (r, g, b)
        draw.line([(0, y), (width, y)], fill=color)
    
    # Add stars
    np.random.seed(42)
    for _ in range(100):
        x = np.random.randint(0, width)
        y = np.random.randint(0, height)
        size = np.random.randint(1, 3)
        brightness = np.random.randint(150, 255)
        star_color = (brightness, brightness, brightness)
        draw.ellipse([x, y, x+size, y+size], fill=star_color)
    
    # Add text
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
        text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
    
    # Title
    draw.text((30, 20), "Prwire.co - Only $10", font=title_font, fill=(255, 215, 0))
    
    # Description
    draw.text((30, 70), "Niche Editorial Links from Popular Sites", font=text_font, fill=(255, 255, 255))
    draw.text((30, 95), "DR 92⚡ Traffic Upto 327 Million", font=text_font, fill=(255, 69, 0))
    draw.text((30, 120), "Increase Authority - Increase Rank", font=text_font, fill=(186, 85, 211))
    
    # Logos
    brands = ['Forbes', 'Yahoo', 'Apnews', 'HT', 'BBC', 'MSN']
    logo_y = 160
    for i, brand in enumerate(brands):
        x = 30 + (i * 120)
        if x + 100 > width:
            x = 30 + ((i - 3) * 120)
            logo_y = 200
        
        # Simple logo box
        draw.rectangle([x, logo_y, x+100, logo_y+30], outline=(138, 43, 226), width=2)
        draw.text((x+10, logo_y+8), brand, font=text_font, fill=(255, 255, 255))
    
    # Save
    compact_path = os.path.join(output_dir, 'compact_banner.png')
    img.save(compact_path, 'PNG', quality=95)
    print(f"Compact banner saved: {compact_path}")

def create_social_banner(output_dir):
    """Create a social media banner (1200x630)"""
    width, height = 1200, 630
    
    # Create background
    img = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(img)
    
    # Gradient background
    for y in range(height):
        r = int(10 + (y / height) * 40)
        g = int(5 + (y / height) * 20)
        b = int(30 + (y / height) * 70)
        color = (r, g, b)
        draw.line([(0, y), (width, y)], fill=color)
    
    # Add stars
    np.random.seed(42)
    for _ in range(300):
        x = np.random.randint(0, width)
        y = np.random.randint(0, height)
        size = np.random.randint(1, 4)
        brightness = np.random.randint(150, 255)
        star_color = (brightness, brightness, brightness)
        draw.ellipse([x, y, x+size, y+size], fill=star_color)
    
    # Add text
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 72)
        subtitle_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
        text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
    
    # Title
    draw.text((60, 50), "Prwire.co", font=title_font, fill=(255, 215, 0))
    draw.text((60, 140), "Only $10", font=subtitle_font, fill=(0, 255, 127))
    
    # Description
    draw.text((60, 220), "Niche Editorial Links from Popular Sites", font=text_font, fill=(255, 255, 255))
    draw.text((60, 270), "DR 92⚡ Traffic Upto 327 Million", font=text_font, fill=(255, 69, 0))
    draw.text((60, 320), "Increase Authority - Increase Rank", font=text_font, fill=(186, 85, 211))
    
    # Large logo section
    brands = ['Forbes', 'Yahoo', 'Apnews', 'HT', 'BBC', 'MSN']
    logo_start_y = 400
    for i, brand in enumerate(brands):
        x = 60 + (i * 180)
        y = logo_start_y
        
        if i >= 3:
            x = 60 + ((i - 3) * 180)
            y = logo_start_y + 100
        
        # Logo placeholder
        draw.rectangle([x, y, x+160, y+80], outline=(138, 43, 226), width=3)
        draw.rectangle([x+3, y+3, x+157, y+77], fill=(25, 25, 50))
        
        # Center text
        bbox = draw.textbbox((0, 0), brand, font=text_font)
        text_width = bbox[2] - bbox[0]
        text_x = x + (160 - text_width) // 2
        draw.text((text_x, y+25), brand, font=text_font, fill=(255, 255, 255))
    
    # Save
    social_path = os.path.join(output_dir, 'social_banner.png')
    img.save(social_path, 'PNG', quality=95)
    print(f"Social media banner saved: {social_path}")

def main():
    screenshots_dir = "/root/scap/Banner/logos"
    output_dir = "/root/scap/Banner/banner_project"
    
    print("🔍 Advanced logo extraction...")
    
    # Advanced logo extraction
    extractor = AdvancedLogoExtractor(screenshots_dir, os.path.join(output_dir, "advanced_extraction"))
    extracted_regions = extractor.process_all_screenshots()
    
    print("\n🎨 Creating banner variations...")
    create_banner_variations()
    
    print("\n✅ All banners created successfully!")

if __name__ == "__main__":
    main()
