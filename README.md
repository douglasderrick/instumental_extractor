# Instrumental Extractor

A simple Python script that extracts instrumentals from audio files by removing vocals using center channel extraction and spectral gating techniques.

## 🎯 Goal

**First Priority: Get it working!** This project focuses on creating a functional instrumental extractor that you can use immediately, with plans to improve quality over time.

## 🚀 Quick Start

### Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Test the installation:
```bash
python test_extractor.py
```

### Basic Usage

```bash
# Extract instrumental using default method (center channel)
python instrumental_extractor.py input_song.mp3

# Specify output file
python instrumental_extractor.py input_song.mp3 -o my_instrumental.wav

# Use spectral gating method
python instrumental_extractor.py input_song.mp3 -m spectral

# Set quality level
python instrumental_extractor.py input_song.mp3 -q high
```

## 🔧 How It Works

### Phase 1: Core Functionality (Current)
- **Center Channel Extraction**: Removes the center channel where vocals are typically mixed
- **Spectral Gating**: Alternative method using frequency-based filtering
- **Basic Audio Processing**: Loads, processes, and saves audio files

### Phase 2: Quality Improvements (Next)
- Enhanced vocal removal algorithms
- Better frequency analysis
- Audio enhancement features

### Phase 3: User Experience (Future)
- Command line interface improvements
- Batch processing
- Progress indicators

### Phase 4: Advanced Features (Later)
- AI-powered separation (Spleeter, Demucs)
- GPU acceleration
- Professional-grade quality

## 📁 Project Structure

```
instumental_extractor/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── instrumental_extractor.py    # Main extraction script
└── test_extractor.py           # Test script
```

## 🎵 Supported Audio Formats

- **Input**: MP3, WAV, FLAC, M4A (via librosa)
- **Output**: WAV (high quality, uncompressed)

## ⚙️ Command Line Options

- `input`: Input audio file path (required)
- `-o, --output`: Output file path (optional, auto-generated if not provided)
- `-m, --method`: Extraction method: `center` (default) or `spectral`
- `-q, --quality`: Processing quality: `low`, `medium` (default), or `high`

## 🧪 Testing

Run the test suite to verify everything works:

```bash
python test_extractor.py
```

This will:
- Create a synthetic test audio file
- Test the extraction process
- Verify output file creation
- Clean up test files automatically

## 🔍 Technical Details

### Center Channel Extraction
- Extracts the center channel (L+R)/2
- Subtracts center from both left and right channels
- Preserves stereo separation of instruments
- Simple but effective for many songs

### Spectral Gating
- Applies high-pass filtering
- Uses amplitude thresholding
- Alternative approach for different audio characteristics

## 🚧 Current Limitations

- Basic vocal removal (not AI-powered)
- May not work well with heavily processed audio
- Quality depends on original mix characteristics
- Center channel method works best with traditional stereo mixes

## 🛠️ Development Status

- ✅ **Phase 1 Complete**: Basic working extractor
- 🔄 **Phase 2**: Quality improvements in progress
- ⏳ **Phase 3**: User experience enhancements (planned)
- ⏳ **Phase 4**: AI integration (future)

## 🤝 Contributing

This is a personal project focused on getting a working solution first. Feel free to:
- Report bugs
- Suggest improvements
- Fork and enhance

## 📝 License

Personal project - use at your own discretion.

---

**Remember: The goal is to have it working first, then improve quality!** 🎯
