#!/usr/bin/env python3
"""
Test script for the instrumental extractor.
This script tests the basic functionality without requiring real audio files.
"""

import numpy as np
import soundfile as sf
import os
from instrumental_extractor import extract_instrumental, center_channel_extraction


def create_test_audio(duration=5, sr=44100, filename="test_audio.wav"):
    """Create a simple test audio file with vocals and instruments."""
    t = np.linspace(0, duration, int(sr * duration), False)
    
    # Create instrumental track (stereo)
    instrumental_left = np.sin(2 * np.pi * 440 * t) * 0.3  # A note
    instrumental_right = np.sin(2 * np.pi * 330 * t) * 0.3  # E note
    
    # Add some harmonics
    instrumental_left += np.sin(2 * np.pi * 880 * t) * 0.1
    instrumental_right += np.sin(2 * np.pi * 660 * t) * 0.1
    
    # Create vocal track (center channel)
    vocals = np.sin(2 * np.pi * 220 * t) * 0.4  # Lower frequency for vocals
    
    # Mix them together
    mixed_left = instrumental_left + vocals
    mixed_right = instrumental_right + vocals
    
    # Combine into stereo
    mixed_audio = np.vstack([mixed_left, mixed_right])
    
    # Save test file
    sf.write(filename, mixed_audio.T, sr)
    print(f"Created test audio file: {filename}")
    
    return filename


def test_basic_functionality():
    """Test the basic functionality of the extractor."""
    print("Testing instrumental extractor...")
    
    # Create test audio
    test_file = create_test_audio()
    
    try:
        # Test extraction
        success = extract_instrumental(test_file, "test_instrumental.wav")
        
        if success:
            print("✅ Basic functionality test passed!")
            
            # Check if output file exists
            if os.path.exists("test_instrumental.wav"):
                print("✅ Output file created successfully!")
            else:
                print("❌ Output file not found!")
                
        else:
            print("❌ Extraction failed!")
            
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
    
    finally:
        # Clean up test files
        for file in [test_file, "test_instrumental.wav"]:
            if os.path.exists(file):
                os.remove(file)
                print(f"Cleaned up: {file}")


def test_center_channel_extraction():
    """Test the center channel extraction function directly."""
    print("\nTesting center channel extraction...")
    
    # Create simple test data
    test_audio = np.array([
        [1.0, 0.5, 0.0, -0.5, -1.0],  # Left channel
        [1.0, 0.5, 0.0, -0.5, -1.0]   # Right channel (same as left for testing)
    ])
    
    try:
        result = center_channel_extraction(test_audio, 44100)
        
        if result is not None and result.shape == test_audio.shape:
            print("✅ Center channel extraction test passed!")
            print(f"Input shape: {test_audio.shape}, Output shape: {result.shape}")
        else:
            print("❌ Center channel extraction test failed!")
            
    except Exception as e:
        print(f"❌ Center channel extraction test failed with error: {e}")


if __name__ == "__main__":
    print("Running instrumental extractor tests...\n")
    
    test_center_channel_extraction()
    test_basic_functionality()
    
    print("\nTests completed!") 