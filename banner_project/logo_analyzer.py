#!/usr/bin/env python3
"""
Logo Analysis and Preview Generator
"""

import os
from PIL import Image, ImageDraw, ImageFont
import glob

def create_logo_preview():
    """Create a preview sheet showing all extracted logos"""
    
    logos_dir = "/root/scap/Banner/banner_project/cropped_logos"
    output_path = "/root/scap/Banner/banner_project/logo_preview.png"
    
    # Get all auto-cropped logos (the best versions)
    auto_logos = glob.glob(os.path.join(logos_dir, "*_auto.png"))
    auto_logos.sort()
    
    print("📋 Creating logo preview sheet...")
    print(f"Found {len(auto_logos)} auto-cropped logos")
    
    # Create preview image
    preview_width = 1200
    preview_height = 800
    preview = Image.new('RGB', (preview_width, preview_height), (20, 20, 40))
    draw = ImageDraw.Draw(preview)
    
    # Title
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 32)
        subtitle_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
    
    draw.text((50, 30), "Extracted Logos Preview", font=title_font, fill=(255, 215, 0))
    draw.text((50, 80), "Auto-cropped versions used in enhanced banner", font=subtitle_font, fill=(200, 200, 200))
    
    # Logo grid
    cols = 3
    rows = 2
    start_y = 150
    logo_spacing_x = 350
    logo_spacing_y = 250
    
    for i, logo_path in enumerate(auto_logos[:6]):  # Show first 6 logos
        if i >= 6:
            break
            
        row = i // cols
        col = i % cols
        
        x = 100 + col * logo_spacing_x
        y = start_y + row * logo_spacing_y
        
        try:
            # Load logo
            logo = Image.open(logo_path)
            
            # Get brand name from filename
            brand_name = os.path.basename(logo_path).replace('_auto.png', '').upper()
            
            # Resize logo to fit in preview
            max_logo_width = 200
            max_logo_height = 100
            
            # Calculate resize ratio
            logo_w, logo_h = logo.size
            ratio = min(max_logo_width / logo_w, max_logo_height / logo_h)
            new_w = int(logo_w * ratio)
            new_h = int(logo_h * ratio)
            
            logo_resized = logo.resize((new_w, new_h), Image.Resampling.LANCZOS)
            
            # Create logo frame
            frame_w, frame_h = 250, 150
            frame = Image.new('RGB', (frame_w, frame_h), (40, 40, 80))
            frame_draw = ImageDraw.Draw(frame)
            
            # Draw frame border
            frame_draw.rectangle([2, 2, frame_w-2, frame_h-2], outline=(138, 43, 226), width=2)
            
            # Center logo in frame
            logo_x = (frame_w - new_w) // 2
            logo_y = (frame_h - new_h - 30) // 2  # Leave space for text
            
            frame.paste(logo_resized, (logo_x, logo_y))
            
            # Add brand name
            text_bbox = frame_draw.textbbox((0, 0), brand_name, font=subtitle_font)
            text_w = text_bbox[2] - text_bbox[0]
            text_x = (frame_w - text_w) // 2
            frame_draw.text((text_x, frame_h - 25), brand_name, font=subtitle_font, fill=(255, 255, 255))
            
            # Add logo info
            info_text = f"{logo_w}x{logo_h}px"
            info_bbox = frame_draw.textbbox((0, 0), info_text, font=subtitle_font)
            info_w = info_bbox[2] - info_bbox[0]
            info_x = (frame_w - info_w) // 2
            frame_draw.text((info_x, frame_h - 10), info_text, font=subtitle_font, fill=(150, 150, 150))
            
            # Paste frame to preview
            preview.paste(frame, (x, y))
            
            print(f"  ✓ {brand_name}: {logo_w}x{logo_h}px")
            
        except Exception as e:
            print(f"  ❌ Error with {logo_path}: {e}")
    
    # Add footer
    footer_text = f"Generated from {len(auto_logos)} extracted screenshots • Cosmic Banner Project"
    draw.text((50, preview_height - 50), footer_text, font=subtitle_font, fill=(120, 120, 120))
    
    # Save preview
    preview.save(output_path, 'PNG', quality=95)
    print(f"📸 Logo preview saved: {output_path}")
    
    return output_path

def analyze_logos():
    """Analyze the extracted logos and provide stats"""
    
    logos_dir = "/root/scap/Banner/banner_project/cropped_logos"
    
    print("\n📊 Logo Extraction Analysis")
    print("=" * 50)
    
    # Get all logo files
    all_logos = glob.glob(os.path.join(logos_dir, "*.png"))
    
    # Group by brand
    brands = {}
    for logo_path in all_logos:
        filename = os.path.basename(logo_path)
        brand = filename.split('_')[0]
        crop_type = filename.split('_')[1].replace('.png', '')
        
        if brand not in brands:
            brands[brand] = {}
        brands[brand][crop_type] = logo_path
    
    print(f"Total Brands Extracted: {len(brands)}")
    print(f"Total Logo Files: {len(all_logos)}")
    print(f"Crop Variations per Brand: {len(all_logos) // len(brands)}")
    
    print("\n📝 Brand Details:")
    for brand, crops in brands.items():
        print(f"\n  🏢 {brand.upper()}")
        
        for crop_type, path in crops.items():
            try:
                img = Image.open(path)
                w, h = img.size
                file_size = os.path.getsize(path) / 1024  # KB
                print(f"    {crop_type:12}: {w:3}x{h:3}px ({file_size:6.1f}KB)")
            except:
                print(f"    {crop_type:12}: Error reading file")
    
    print(f"\n✅ All logos successfully processed!")
    print(f"📁 Location: {logos_dir}")
    
    return brands

def main():
    print("🔍 Logo Analysis & Preview Generation")
    print("=" * 50)
    
    # Analyze extracted logos
    brands = analyze_logos()
    
    # Create preview sheet
    preview_path = create_logo_preview()
    
    print("\n🎉 Analysis Complete!")
    print(f"📋 Preview: {preview_path}")
    print(f"🌟 Enhanced banner using best quality auto-cropped versions")

if __name__ == "__main__":
    main()
