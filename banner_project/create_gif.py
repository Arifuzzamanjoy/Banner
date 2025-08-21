#!/usr/bin/env python3
"""
Create animated GIF from generated frames
"""

from PIL import Image
import os

def create_animated_gif():
    """Create animated GIF from frames"""
    frames_dir = "animation_frames"
    
    if not os.path.exists(frames_dir):
        print("❌ Animation frames directory not found!")
        return
    
    # Get all frame files
    frame_files = []
    for i in range(120):  # 120 frames (60 per slide)
        frame_file = os.path.join(frames_dir, f"frame_{i:03d}.png")
        if os.path.exists(frame_file):
            frame_files.append(frame_file)
    
    if not frame_files:
        print("❌ No frame files found!")
        return
    
    print(f"🎬 Creating GIF from {len(frame_files)} frames...")
    
    # Load all frames
    frames = []
    for frame_file in frame_files:
        frame = Image.open(frame_file)
        frames.append(frame)
    
    # Create animated GIF
    gif_filename = "animated_cosmic_banner.gif"
    
    frames[0].save(
        gif_filename,
        save_all=True,
        append_images=frames[1:],
        duration=100,  # 100ms per frame = 10 FPS
        loop=0,  # Infinite loop
        optimize=True
    )
    
    print(f"✅ Created animated GIF: {gif_filename}")
    
    # Create optimized version
    optimized_filename = "animated_cosmic_banner_optimized.gif"
    
    # Resize frames for optimization
    optimized_frames = []
    for frame in frames[::2]:  # Use every 2nd frame for smaller file
        # Slight resize for optimization
        resized = frame.resize((728, 90), Image.Resampling.LANCZOS)
        optimized_frames.append(resized)
    
    optimized_frames[0].save(
        optimized_filename,
        save_all=True,
        append_images=optimized_frames[1:],
        duration=200,  # 200ms per frame = 5 FPS
        loop=0,
        optimize=True
    )
    
    print(f"✅ Created optimized GIF: {optimized_filename}")
    
    # File sizes
    if os.path.exists(gif_filename):
        size = os.path.getsize(gif_filename) / (1024 * 1024)
        print(f"📊 Full GIF size: {size:.2f} MB")
    
    if os.path.exists(optimized_filename):
        size = os.path.getsize(optimized_filename) / (1024 * 1024)
        print(f"📊 Optimized GIF size: {size:.2f} MB")

if __name__ == "__main__":
    create_animated_gif()
