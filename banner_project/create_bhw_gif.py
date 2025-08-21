#!/usr/bin/env python3
"""
Create animated GIF from BHW banner frames
"""

from PIL import Image
import os

def create_animated_gif():
    """Create animated GIF from BHW banner frames"""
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
    
    print(f"🎬 Creating BHW GIF from {len(frame_files)} frames...")
    
    # Load all frames
    frames = []
    for frame_file in frame_files:
        frame = Image.open(frame_file)
        frames.append(frame)
    
    # Create standard GIF
    gif_path = "animated_bhw_banner.gif"
    frames[0].save(
        gif_path,
        save_all=True,
        append_images=frames[1:],
        duration=50,  # 50ms per frame = 20 FPS
        loop=0,
        optimize=False
    )
    
    # Create optimized GIF
    optimized_gif_path = "animated_bhw_banner_optimized.gif"
    
    # Reduce colors for optimization
    optimized_frames = []
    for frame in frames:
        # Convert to palette mode for smaller file size
        frame_p = frame.convert('P', palette=Image.ADAPTIVE, colors=128)
        optimized_frames.append(frame_p)
    
    optimized_frames[0].save(
        optimized_gif_path,
        save_all=True,
        append_images=optimized_frames[1:],
        duration=50,  # 50ms per frame = 20 FPS
        loop=0,
        optimize=True
    )
    
    # Get file sizes
    original_size = os.path.getsize(gif_path) / (1024 * 1024)  # MB
    optimized_size = os.path.getsize(optimized_gif_path) / (1024 * 1024)  # MB
    
    print(f"✅ Created animated BHW GIF: {gif_path}")
    print(f"✅ Created optimized BHW GIF: {optimized_gif_path}")
    print(f"📊 Full GIF size: {original_size:.2f} MB")
    print(f"📊 Optimized GIF size: {optimized_size:.2f} MB")

if __name__ == "__main__":
    create_animated_gif()
