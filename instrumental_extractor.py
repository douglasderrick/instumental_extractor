#!/usr/bin/env python3
"""
Simple Instrumental Extractor
Extracts instrumentals from audio files using center channel removal.
"""

import argparse
import os
import sys
import numpy as np
import librosa
import soundfile as sf
from scipy import signal
from scipy.io import wavfile


def load_audio(file_path):
    """Load audio file and return audio data and sample rate."""
    try:
        audio, sr = librosa.load(file_path, sr=None, mono=False)
        return audio, sr
    except Exception as e:
        print(f"Error loading audio file: {e}")
        return None, None


def center_channel_extraction(audio, sr):
    """
    Extract instrumental by removing center channel (where vocals typically are).
    This is a simple but effective method for basic vocal removal.
    """
    if len(audio.shape) == 1:
        # Mono audio - convert to stereo first
        audio = np.vstack([audio, audio])
    
    # Ensure we have stereo
    if audio.shape[0] != 2:
        print("Warning: Audio is not stereo. Converting to stereo.")
        if audio.shape[0] == 1:
            audio = np.vstack([audio[0], audio[0]])
        else:
            # Take first two channels if more than 2
            audio = audio[:2]
    
    # Extract center channel (vocals are usually in center)
    center = (audio[0] + audio[1]) / 2
    
    # Remove center from both channels
    instrumental_left = audio[0] - center
    instrumental_right = audio[1] - center
    
    # Combine channels
    instrumental = np.vstack([instrumental_left, instrumental_right])
    
    # Normalize to prevent clipping
    max_val = np.max(np.abs(instrumental))
    if max_val > 0:
        instrumental = instrumental / max_val * 0.95
    
    return instrumental


def spectral_gating(audio, sr, gate_threshold=0.1):
    """
    Alternative method: Spectral gating to remove vocal frequencies.
    """
    if len(audio.shape) == 1:
        audio = np.vstack([audio, audio])
    
    # Apply high-pass filter to remove low frequencies (bass)
    # and focus on vocal range removal
    b, a = signal.butter(4, 100/(sr/2), btype='high')
    
    filtered_audio = np.zeros_like(audio)
    for ch in range(audio.shape[0]):
        filtered_audio[ch] = signal.filtfilt(b, a, audio[ch])
    
    # Apply spectral gating
    # This is a simplified version - in practice you'd want more sophisticated gating
    gate_mask = np.abs(filtered_audio) > gate_threshold
    gated_audio = audio * gate_mask
    
    return gated_audio


def save_audio(audio, sr, output_path):
    """Save audio to file."""
    try:
        # Ensure audio is in the right format for soundfile
        if len(audio.shape) == 1:
            audio = audio.reshape(1, -1)
        
        sf.write(output_path, audio.T, sr)
        print(f"Saved instrumental to: {output_path}")
        return True
    except Exception as e:
        print(f"Error saving audio: {e}")
        return False


def extract_instrumental(input_path, output_path=None, method='center', quality='medium'):
    """
    Main function to extract instrumental from audio file.
    
    Args:
        input_path: Path to input audio file
        output_path: Path for output file (optional)
        method: 'center' or 'spectral'
        quality: 'low', 'medium', 'high' (affects processing time)
    """
    print(f"Loading audio file: {input_path}")
    audio, sr = load_audio(input_path)
    
    if audio is None:
        return False
    
    print(f"Audio loaded: {audio.shape}, Sample rate: {sr}Hz")
    
    # Generate output filename if not provided
    if output_path is None:
        base_name = os.path.splitext(input_path)[0]
        output_path = f"{base_name}_instrumental.wav"
    
    print(f"Processing with method: {method}")
    
    if method == 'center':
        instrumental = center_channel_extraction(audio, sr)
    elif method == 'spectral':
        instrumental = spectral_gating(audio, sr)
    else:
        print(f"Unknown method: {method}. Using center channel extraction.")
        instrumental = center_channel_extraction(audio, sr)
    
    print("Saving instrumental...")
    success = save_audio(instrumental, sr, output_path)
    
    if success:
        print("Instrumental extraction completed successfully!")
        return True
    else:
        print("Failed to save instrumental.")
        return False


def main():
    """Main function with command line interface."""
    parser = argparse.ArgumentParser(description='Extract instrumental from audio file')
    parser.add_argument('input', help='Input audio file path')
    parser.add_argument('-o', '--output', help='Output file path (optional)')
    parser.add_argument('-m', '--method', choices=['center', 'spectral'], 
                       default='center', help='Extraction method (default: center)')
    parser.add_argument('-q', '--quality', choices=['low', 'medium', 'high'],
                       default='medium', help='Processing quality (default: medium)')
    
    args = parser.parse_args()
    
    # Check if input file exists
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' does not exist.")
        sys.exit(1)
    
    # Extract instrumental
    success = extract_instrumental(args.input, args.output, args.method, args.quality)
    
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main() 