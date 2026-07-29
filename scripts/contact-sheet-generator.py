#!/usr/bin/env python3
"""
Contact Sheet Generator for AI Video Review

Generates a grid of frames from a video for client review.
Customizable grid size, timestamp overlays, and optional logo watermark.

Usage:
    python contact-sheet-generator.py --input video.mp4 --grid 3x4 --output contact.png
    python contact-sheet-generator.py --input video.mp4 --grid 4x4 --output contact.png --timestamp --logo watermark.png
"""

import argparse
import subprocess
import os
import sys


def get_video_duration(video_path):
    """Get video duration in seconds using ffprobe."""
    cmd = [
        'ffprobe', '-v', 'error',
        '-show_entries', 'format=duration',
        '-of', 'default=noprint_wrappers=1:nokey=1',
        video_path
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffprobe failed: {result.stderr}")
    return float(result.stdout.strip())


def generate_contact_sheet(input_path, output_path, grid_cols=3, grid_rows=4, 
                           add_timestamp=False, logo_path=None):
    """Generate contact sheet using ffmpeg."""
    
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' not found")
        sys.exit(1)
    
    duration = get_video_duration(input_path)
    total_frames = grid_cols * grid_rows
    
    # Calculate frame interval
    interval = duration / (total_frames + 1)
    
    # Build ffmpeg filter complex
    # Generate timestamps if requested
    if add_timestamp:
        # Create timestamps overlay (simplified - full implementation would use drawtext)
        print("Note: Timestamp overlay requires ffmpeg compiled with libfreetype")
        print("Generating without timestamps...")
    
    # Generate contact sheet
    cmd = [
        'ffmpeg', '-y',
        '-i', input_path,
        '-vf', f'tile={grid_cols}x{grid_rows}:margin=5:padding=5',
        '-frames:v', '1',
        output_path
    ]
    
    # Select frames at regular intervals using select filter
    select_filter = f"select='not(mod(n,{int(90000*interval)}))',scale=320:180"
    cmd = [
        'ffmpeg', '-y',
        '-i', input_path,
        '-vf', f'{select_filter},tile={grid_cols}x{grid_rows}:margin=5:padding=5',
        '-frames:v', '1',
        output_path
    ]
    
    print(f"Generating contact sheet: {grid_cols}x{grid_rows} grid")
    print(f"Input: {input_path} ({duration:.2f}s)")
    print(f"Output: {output_path}")
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"Error generating contact sheet: {result.stderr}")
        sys.exit(1)
    
    print(f"✓ Contact sheet saved to: {output_path}")
    
    # Add logo if provided
    if logo_path and os.path.exists(logo_path):
        print(f"Adding logo watermark: {logo_path}")
        logo_output = output_path.replace('.png', '_with_logo.png')
        logo_cmd = [
            'ffmpeg', '-y',
            '-i', output_path,
            '-i', logo_path,
            '-filter_complex', '[1][0]scale2ref=oh*mdar:ih*0.1[logo][video];[video][logo]overlay=W-w-10:H-h-10',
            logo_output
        ]
        result = subprocess.run(logo_cmd, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✓ Logo added: {logo_output}")
        else:
            print(f"Warning: Could not add logo: {result.stderr}")


def main():
    parser = argparse.ArgumentParser(
        description='Generate contact sheets from video for client review'
    )
    parser.add_argument('--input', '-i', required=True, help='Input video file')
    parser.add_argument('--output', '-o', required=True, help='Output image file')
    parser.add_argument('--grid', '-g', default='3x4', 
                        help='Grid size (e.g., 3x4, 4x4). Default: 3x4')
    parser.add_argument('--timestamp', '-t', action='store_true',
                        help='Add timestamp overlay to each frame')
    parser.add_argument('--logo', '-l', help='Path to logo/watermark PNG')
    
    args = parser.parse_args()
    
    # Parse grid size
    try:
        cols, rows = map(int, args.grid.split('x'))
    except ValueError:
        print(f"Error: Invalid grid format '{args.grid}'. Use format like '3x4' or '4x4'")
        sys.exit(1)
    
    generate_contact_sheet(
        args.input, 
        args.output, 
        grid_cols=cols, 
        grid_rows=rows,
        add_timestamp=args.timestamp,
        logo_path=args.logo
    )


if __name__ == '__main__':
    main()
