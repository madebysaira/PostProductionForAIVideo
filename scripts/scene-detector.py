#!/usr/bin/env python3
"""
Scene Detector for AI Video

Detects scene cuts/transitions in a video and outputs JSON with timestamps.
Output format is compatible with Remotion timing imports.

Usage:
    python scene-detector.py --input video.mp4 --output scenes.json
    python scene-detector.py --input video.mp4 --output scenes.json --threshold 0.4
"""

import argparse
import subprocess
import json
import os
import sys


def detect_scenes(input_path, output_path, threshold=0.3):
    """
    Detect scene cuts using ffmpeg's scene detection filter.
    
    Args:
        input_path: Input video file
        output_path: Output JSON file
        threshold: Sensitivity threshold (0.0-1.0, lower = more sensitive)
    """
    
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' not found")
        sys.exit(1)
    
    # Use ffmpeg's select filter with scene change detection
    # This uses the difference between consecutive frames
    cmd = [
        'ffmpeg', '-i', input_path,
        '-filter_complex', f'scenecut={threshold}',
        '-f', 'null', '-'
    ]
    
    print(f"Detecting scenes in: {input_path}")
    print(f"Threshold: {threshold} (lower = more sensitive)")
    
    # Run ffmpeg and capture stderr (where scene info is printed)
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    # Parse scene change timestamps from stderr
    # ffmpeg outputs lines like: "scenecut: scene change at frame 1234"
    scenes = []
    current_time = 0.0
    
    for line in result.stderr.split('\n'):
        if 'scene change' in line or 'scenecut' in line:
            # Extract frame number or timestamp
            # This is a simplified parser - adjust based on your ffmpeg output
            try:
                parts = line.split()
                for i, part in enumerate(parts):
                    if part == 'at' and i+1 < len(parts):
                        frame_num = int(parts[i+1])
                        # Convert frame to timestamp (assuming 30fps)
                        timestamp = frame_num / 30.0
                        scenes.append({
                            'frame': frame_num,
                            'time': round(timestamp, 3)
                        })
            except (ValueError, IndexError):
                continue
    
    # If no scenes detected, create a single scene for the whole video
    if not scenes:
        # Get video duration
        duration_cmd = [
            'ffprobe', '-v', 'error',
            '-show_entries', 'format=duration',
            '-of', 'default=noprint_wrappers=1:nokey=1',
            input_path
        ]
        dur_result = subprocess.run(duration_cmd, capture_output=True, text=True)
        if dur_result.returncode == 0:
            duration = float(dur_result.stdout.strip())
            scenes = [{'frame': 0, 'time': 0.0, 'duration': duration}]
            print(f"No scene cuts detected. Single scene: {duration:.2f}s")
        else:
            scenes = [{'frame': 0, 'time': 0.0}]
    
    # Add duration to each scene
    for i, scene in enumerate(scenes):
        if i < len(scenes) - 1:
            scene['duration'] = round(scenes[i+1]['time'] - scene['time'], 3)
        else:
            # Last scene: get total duration
            if 'duration' not in scene:
                duration_cmd = [
                    'ffprobe', '-v', 'error',
                    '-show_entries', 'format=duration',
                    '-of', 'default=noprint_wrappers=1:nokey=1',
                    input_path
                ]
                dur_result = subprocess.run(duration_cmd, capture_output=True, text=True)
                if dur_result.returncode == 0:
                    total_duration = float(dur_result.stdout.strip())
                    scene['duration'] = round(total_duration - scene['time'], 3)
    
    # Write output JSON
    output_data = {
        'video': os.path.basename(input_path),
        'total_scenes': len(scenes),
        'scenes': scenes
    }
    
    with open(output_path, 'w') as f:
        json.dump(output_data, f, indent=2)
    
    print(f"✓ Detected {len(scenes)} scenes")
    print(f"✓ Output saved to: {output_path}")
    
    # Print summary
    print(f"\nScene summary:")
    for i, scene in enumerate(scenes[:10]):  # Show first 10
        print(f"  Scene {i+1}: {scene['time']:.2f}s - {scene['time'] + scene.get('duration', 0):.2f}s ({scene.get('duration', 0):.2f}s)")
    if len(scenes) > 10:
        print(f"  ... and {len(scenes) - 10} more scenes")


def main():
    parser = argparse.ArgumentParser(
        description='Detect scene cuts in video for Remotion timing'
    )
    parser.add_argument('--input', '-i', required=True, help='Input video file')
    parser.add_argument('--output', '-o', required=True, help='Output JSON file')
    parser.add_argument('--threshold', '-t', type=float, default=0.3,
                        help='Detection threshold (0.0-1.0). Default: 0.3')
    
    args = parser.parse_args()
    
    if not 0.0 <= args.threshold <= 1.0:
        print("Error: Threshold must be between 0.0 and 1.0")
        sys.exit(1)
    
    detect_scenes(args.input, args.output, args.threshold)


if __name__ == '__main__':
    main()
