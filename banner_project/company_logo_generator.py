#!/usr/bin/env python3
"""
Company Logo Generator
Creates programmatic versions of popular company logos using PIL
"""

from PIL import Image, ImageDraw, ImageFont
import os
import math

class CompanyLogoGenerator:
    def __init__(self, output_dir="generated_logos"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
    def get_font(self, size, bold=False):
        """Get a font with fallbacks"""
        font_paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/System/Library/Fonts/Arial.ttf",
            "/Windows/Fonts/arial.ttf"
        ]
        
        for font_path in font_paths:
            try:
                return ImageFont.truetype(font_path, size)
            except:
                continue
        
        # Fallback to default font
        try:
            return ImageFont.load_default()
        except:
            return None

    def create_forbes_logo(self, width=200, height=60):
        """Create Forbes-style logo"""
        img = Image.new('RGB', (width, height), '#1e3a8a')  # Forbes blue
        draw = ImageDraw.Draw(img)
        
        # Forbes text
        font = self.get_font(int(height * 0.5), bold=True)
        text = "FORBES"
        
        # Center the text
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        draw.text((x, y), text, fill='white', font=font)
        
        # Add a subtle border
        draw.rectangle([(2, 2), (width-3, height-3)], outline='white', width=1)
        
        return img

    def create_yahoo_logo(self, width=200, height=60):
        """Create Yahoo-style logo"""
        img = Image.new('RGB', (width, height), '#7c3aed')  # Yahoo purple
        draw = ImageDraw.Draw(img)
        
        # Yahoo text with exclamation
        font = self.get_font(int(height * 0.4), bold=True)
        text = "yahoo!"
        
        # Center the text
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        draw.text((x, y), text, fill='white', font=font)
        
        return img

    def create_ap_logo(self, width=200, height=60):
        """Create Associated Press style logo"""
        img = Image.new('RGB', (width, height), 'white')
        draw = ImageDraw.Draw(img)
        
        # AP text
        font = self.get_font(int(height * 0.6), bold=True)
        text = "AP"
        
        # Center the text
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        draw.text((x, y), text, fill='black', font=font)
        
        # Add red accent
        draw.rectangle([(0, 0), (10, height)], fill='#dc2626')
        draw.rectangle([(width-10, 0), (width, height)], fill='#dc2626')
        
        return img

    def create_ht_logo(self, width=200, height=60):
        """Create Hindustan Times style logo"""
        img = Image.new('RGB', (width, height), '#06b6d4')  # Cyan
        draw = ImageDraw.Draw(img)
        
        # HT text
        font = self.get_font(int(height * 0.5), bold=True)
        text = "HT"
        
        # Center the text
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        draw.text((x, y), text, fill='white', font=font)
        
        # Add decorative elements
        draw.ellipse([(5, height//4), (15, 3*height//4)], fill='white')
        draw.ellipse([(width-15, height//4), (width-5, 3*height//4)], fill='white')
        
        return img

    def create_bbc_logo(self, width=200, height=60):
        """Create BBC style logo"""
        img = Image.new('RGB', (width, height), 'black')
        draw = ImageDraw.Draw(img)
        
        # BBC text in boxes
        font = self.get_font(int(height * 0.4), bold=True)
        
        # Create three boxes for B B C
        box_width = width // 4
        box_height = height - 10
        box_y = 5
        
        letters = ['B', 'B', 'C']
        for i, letter in enumerate(letters):
            box_x = 10 + i * (box_width + 5)
            
            # White box
            draw.rectangle([(box_x, box_y), (box_x + box_width, box_y + box_height)], fill='white')
            
            # Black letter
            bbox = draw.textbbox((0, 0), letter, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            letter_x = box_x + (box_width - text_width) // 2
            letter_y = box_y + (box_height - text_height) // 2
            
            draw.text((letter_x, letter_y), letter, fill='black', font=font)
        
        return img

    def create_msn_logo(self, width=200, height=60):
        """Create MSN style logo"""
        img = Image.new('RGB', (width, height), '#0ea5e9')  # Sky blue
        draw = ImageDraw.Draw(img)
        
        # MSN text
        font = self.get_font(int(height * 0.5), bold=True)
        text = "MSN"
        
        # Center the text
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        draw.text((x, y), text, fill='white', font=font)
        
        # Add Microsoft-style squares
        square_size = 8
        colors = ['#f25022', '#7fba00', '#00a4ef', '#ffb900']
        positions = [(10, 10), (22, 10), (10, 22), (22, 22)]
        
        for i, (sx, sy) in enumerate(positions):
            draw.rectangle([(sx, sy), (sx + square_size, sy + square_size)], fill=colors[i])
        
        return img

    def create_insider_logo(self, width=200, height=60):
        """Create Business Insider style logo"""
        img = Image.new('RGB', (width, height), '#0ea5e9')  # Blue
        draw = ImageDraw.Draw(img)
        
        # INSIDER text
        font = self.get_font(int(height * 0.3), bold=True)
        text = "INSIDER"
        
        # Center the text
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        draw.text((x, y), text, fill='white', font=font)
        
        # Add accent line
        draw.rectangle([(10, height - 8), (width - 10, height - 4)], fill='#fbbf24')
        
        return img

    def create_reuters_logo(self, width=200, height=60):
        """Create Reuters style logo"""
        img = Image.new('RGB', (width, height), '#ff6b35')  # Reuters orange
        draw = ImageDraw.Draw(img)
        
        # Reuters text
        font = self.get_font(int(height * 0.35), bold=True)
        text = "REUTERS"
        
        # Center the text
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        draw.text((x, y), text, fill='white', font=font)
        
        return img

    def create_bloomberg_logo(self, width=200, height=60):
        """Create Bloomberg style logo"""
        img = Image.new('RGB', (width, height), 'black')
        draw = ImageDraw.Draw(img)
        
        # Bloomberg text
        font = self.get_font(int(height * 0.3), bold=True)
        text = "BLOOMBERG"
        
        # Center the text
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        draw.text((x, y), text, fill='white', font=font)
        
        # Add accent squares
        square_size = 6
        for i in range(5):
            sx = 10 + i * 8
            draw.rectangle([(sx, height - 12), (sx + square_size, height - 6)], fill='#fbbf24')
        
        return img

    def generate_all_logos(self, logo_width=200, logo_height=60):
        """Generate all company logos"""
        logos = {
            'forbes': self.create_forbes_logo,
            'yahoo': self.create_yahoo_logo,
            'ap': self.create_ap_logo,
            'ht': self.create_ht_logo,
            'bbc': self.create_bbc_logo,
            'msn': self.create_msn_logo,
            'insider': self.create_insider_logo,
            'reuters': self.create_reuters_logo,
            'bloomberg': self.create_bloomberg_logo
        }
        
        created_logos = []
        
        for name, create_func in logos.items():
            try:
                logo = create_func(logo_width, logo_height)
                filename = f"{name}_logo.png"
                filepath = os.path.join(self.output_dir, filename)
                logo.save(filepath, 'PNG')
                created_logos.append((name, filepath))
                print(f"✅ Created {name} logo: {filepath}")
            except Exception as e:
                print(f"❌ Failed to create {name} logo: {e}")
        
        return created_logos

    def create_logo_showcase(self, created_logos):
        """Create a showcase image with all logos"""
        if not created_logos:
            return None
            
        # Calculate grid dimensions
        cols = 3
        rows = (len(created_logos) + cols - 1) // cols
        
        logo_width, logo_height = 200, 60
        padding = 20
        
        showcase_width = cols * logo_width + (cols + 1) * padding
        showcase_height = rows * logo_height + (rows + 1) * padding + 60  # Extra space for title
        
        # Create showcase image
        showcase = Image.new('RGB', (showcase_width, showcase_height), '#f8fafc')
        draw = ImageDraw.Draw(showcase)
        
        # Add title
        title_font = self.get_font(24, bold=True)
        title = "Generated Company Logos"
        bbox = draw.textbbox((0, 0), title, font=title_font)
        title_width = bbox[2] - bbox[0]
        title_x = (showcase_width - title_width) // 2
        draw.text((title_x, 20), title, fill='#1f2937', font=title_font)
        
        # Place logos
        for i, (name, filepath) in enumerate(created_logos):
            row = i // cols
            col = i % cols
            
            x = padding + col * (logo_width + padding)
            y = 60 + padding + row * (logo_height + padding)
            
            try:
                logo = Image.open(filepath)
                showcase.paste(logo, (x, y))
                
                # Add logo name
                name_font = self.get_font(12)
                name_bbox = draw.textbbox((0, 0), name.upper(), font=name_font)
                name_width = name_bbox[2] - name_bbox[0]
                name_x = x + (logo_width - name_width) // 2
                name_y = y + logo_height + 5
                draw.text((name_x, name_y), name.upper(), fill='#374151', font=name_font)
                
            except Exception as e:
                print(f"Error adding {name} to showcase: {e}")
        
        return showcase

def main():
    print("🚀 Starting Company Logo Generator...")
    
    generator = CompanyLogoGenerator()
    
    # Generate all logos
    created_logos = generator.generate_all_logos()
    
    if created_logos:
        print(f"\n✅ Successfully created {len(created_logos)} logos!")
        
        # Create showcase
        showcase = generator.create_logo_showcase(created_logos)
        if showcase:
            showcase_path = os.path.join(generator.output_dir, "logo_showcase.png")
            showcase.save(showcase_path, 'PNG')
            print(f"🎨 Created logo showcase: {showcase_path}")
        
        print("\n📁 Generated files:")
        for name, filepath in created_logos:
            print(f"   - {filepath}")
        if showcase:
            print(f"   - {showcase_path}")
            
    else:
        print("❌ No logos were created successfully.")

if __name__ == "__main__":
    main()
