# ViralClip Maker 🎬✂️

Transform YouTube videos into viral short clips with AI-powered caption detection and smart moment extraction. 100% free, no API keys required!

![ViralClip Maker](https://img.shields.io/badge/React-18.2.0-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green) ![License](https://img.shields.io/badge/license-MIT-blue)

## ✨ Features

- 🎥 **Automatic Clip Generation**: Generates 5-8 viral-worthy short clips (15-60 seconds) from any YouTube video
- 📝 **Smart Caption Extraction**: 3-tier fallback system (YouTube auto-captions → youtube-transcript-api → faster-whisper)
- 🔥 **Viral Moment Detection**: Rule-based algorithm that scores segments based on keywords, punctuation, and engagement patterns
- 💬 **Burned-in Captions**: Professional captions automatically burned into video clips
- 🎨 **Beautiful UI**: Modern dark-themed React interface with real-time progress tracking
- 💾 **Easy Downloads**: Preview and download clips directly from your browser
- 🆓 **100% Free**: No API keys, no subscriptions, completely local processing

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **yt-dlp** - YouTube video downloader
- **FFmpeg** - Video processing and caption burning
- **faster-whisper** - Local speech-to-text (fallback option)
- **youtube-transcript-api** - Caption scraping

### Frontend
- **React 18** - UI framework
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Utility-first styling
- **Axios** - HTTP client
- **React Icons** - Icon library

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.12+** ([Download](https://www.python.org/downloads/))
- **Node.js 18+** ([Download](https://nodejs.org/))
- **FFmpeg** (Required for video processing)
  - **macOS**: `brew install ffmpeg`
  - **Ubuntu/Debian**: `sudo apt install ffmpeg`
  - **Windows**: [Download from ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd viralclip-maker
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install Python dependencies
pip install -r requirements.txt
```

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd ../frontend

# Install npm dependencies
npm install
```

## 🏃 Running the Application

You'll need to run both the backend and frontend servers.

### Terminal 1: Start Backend Server

```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: `http://localhost:8000`

### Terminal 2: Start Frontend Dev Server

```bash
cd frontend
npm run dev
```

Frontend will be available at: `http://localhost:5173`

## 📖 Usage

1. **Open your browser** and navigate to `http://localhost:5173`

2. **Paste a YouTube URL** into the input field

3. **Click "Generate Viral Clips"** and wait for processing to complete

4. **Processing stages**:
   - 🔽 Downloading video from YouTube
   - 📝 Extracting captions (tries 3 methods automatically)
   - 🔍 Finding viral moments using keyword analysis
   - 🎬 Generating clips with burned-in captions
   - ✅ Ready!

5. **Preview and download** your generated clips

## 🧠 How It Works

### Caption Extraction (3-Tier Fallback)

1. **YouTube Auto-Captions** (Fastest) - Uses yt-dlp to fetch built-in captions
2. **youtube-transcript-api** (Fast) - Scrapes YouTube's transcript API
3. **faster-whisper** (Slowest, most accurate) - Local AI transcription using Whisper model

### Viral Moment Detection Algorithm

The algorithm scores video segments based on:

- **High-impact keywords** (5 pts): "amazing", "crazy", "shocking", "unbelievable", "insane"
- **Medium-impact keywords** (3 pts): "wait", "but", "actually", "literally"
- **Punctuation** (2 pts): Exclamation marks and questions
- **Sentence length** - Penalizes very short or very long segments
- **Question hooks** - Bonus for rhetorical questions
- **Position bias** - Slightly favors clips from video start/middle

### Clip Generation

- Clips are cut from the original video using FFmpeg
- Captions are burned in using FFmpeg's `subtitles` filter with:
  - White text with black outline for readability
  - Semi-transparent black background
  - Bottom-center positioning
  - Accurate word-level timing

## ⚙️ Configuration

### Backend Configuration

Edit `backend/app/config.py` to customize:

```python
MAX_CLIPS = 8                 # Maximum clips to generate
MIN_CLIPS = 5                 # Minimum clips to generate
MIN_CLIP_DURATION = 15        # Minimum clip length (seconds)
MAX_CLIP_DURATION = 60        # Maximum clip length (seconds)
MIN_GAP_BETWEEN_CLIPS = 10    # Minimum gap between clips (seconds)
FILE_RETENTION_HOURS = 1      # Auto-cleanup after N hours
```

### Viral Keywords

Customize the viral keyword dictionary in `backend/app/config.py`:

```python
VIRAL_KEYWORDS = {
    "high": ["amazing", "crazy", "shocking", ...],
    "medium": ["wait", "but", "actually", ...],
    "low": ["interesting", "cool", "nice", ...]
}
```

## 📁 Project Structure

```
viralclip-maker/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app & routes
│   │   ├── config.py            # Configuration
│   │   └── models.py            # Pydantic models
│   ├── services/
│   │   ├── video_downloader.py  # yt-dlp wrapper
│   │   ├── caption_extractor.py # Multi-tier caption extraction
│   │   ├── viral_detector.py    # Viral moment scoring
│   │   ├── clip_generator.py    # FFmpeg clip generation
│   │   └── cleanup.py           # File cleanup service
│   ├── utils/
│   │   └── file_manager.py      # File management utilities
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── VideoInput.jsx
│   │   │   ├── ProcessingSteps.jsx
│   │   │   ├── ClipGrid.jsx
│   │   │   └── ClipCard.jsx
│   │   ├── contexts/
│   │   │   └── AppContext.jsx
│   │   ├── hooks/
│   │   │   └── useProcessing.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   └── vite.config.js
├── temp/                        # Temporary files (auto-created)
├── .gitignore
└── README.md
```

## 🐛 Troubleshooting

### FFmpeg Not Found

**Error**: `ffmpeg: command not found`

**Solution**: Install FFmpeg and ensure it's in your system PATH:
- macOS: `brew install ffmpeg`
- Ubuntu: `sudo apt install ffmpeg`
- Windows: Download from ffmpeg.org and add to PATH

### yt-dlp Download Errors

**Error**: "Video unavailable" or download fails

**Possible causes**:
- Video is private/removed
- Geographic restrictions
- Age-restricted content

**Solution**: Try a different public video

### No Captions Found

**Error**: "No captions found"

**Solution**: 
- Ensure the video has captions (auto-generated or manual)
- If using faster-whisper, first run will download ~1-3GB model (this is normal)
- Try a video with clear spoken audio

### Port Already in Use

**Error**: `Address already in use`

**Solution**: Change the port in config or kill the process using the port:
- Backend: Edit `BACKEND_PORT` in `config.py`
- Frontend: Edit `server.port` in `vite.config.js`

### Memory Issues with faster-whisper

If you encounter memory issues when using faster-whisper:

1. Use a smaller model in `caption_extractor.py`:
   ```python
   model = WhisperModel("tiny", device="cpu", compute_type="int8")  # Instead of "base"
   ```

2. Or skip Whisper entirely by ensuring videos have YouTube captions

## 🔒 Privacy & Legal

### Privacy
- All processing happens **locally on your machine**
- No data is sent to external servers (except downloading from YouTube)
- No user accounts, tracking, or analytics

### Legal Disclaimer
⚠️ **This tool is for personal use only.**

- Downloading YouTube videos may violate [YouTube's Terms of Service](https://www.youtube.com/t/terms)
- Users are responsible for ensuring they have the right to download and modify content
- Respect copyright and intellectual property rights
- Use at your own risk

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - Excellent YouTube downloader
- [FFmpeg](https://ffmpeg.org/) - The backbone of video processing
- [faster-whisper](https://github.com/guillaumekln/faster-whisper) - Fast and accurate transcription
- [FastAPI](https://fastapi.tiangolo.com/) - Modern Python web framework
- [React](https://react.dev/) - UI framework

## 📧 Support

If you encounter issues or have questions:
1. Check the [Troubleshooting](#-troubleshooting) section
2. Search existing issues
3. Create a new issue with detailed information

---

**Made with ❤️ for content creators**

Happy clipping! 🎬✨
