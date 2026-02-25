# YouTube MP3/MP4 Downloader

A command-line application that allows users to download YouTube videos in MP3 or MP4 format. Built with Python and `yt-dlp`, this tool supports batch downloading from a text file or single video downloads with a simple, intuitive interface.

## Prerequisites

Ensure that you have the following installed:

- **Python** (use `python` or `python3` based on your installation)
- **FFmpeg** (required for audio/video processing)
- **pip** (Python package manager)

### Install Required Tools

For **FFmpeg installation**, follow the guide for your OS:
- **macOS**: `brew install ffmpeg`
- **Ubuntu/Debian**: `sudo apt-get install ffmpeg`
- **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html) or use `choco install ffmpeg`

## Setup Instructions

Follow these steps to set up the project:

### 1. Clone or Download the Repository

```bash
git clone [your-repo-url]
cd youtube-downloader
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Python Dependencies

Ensure you're in the root directory of the project, then run:

```bash
pip install -r requirements.txt
```

### 4. Verify Installation

Test that everything is working:

```bash
python youtube_downloader.py --help
```

## Usage Instructions

### Download a Single Video

Download a single YouTube video in MP4 format (default):

```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

Download a single video as MP3:

```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --format mp3
```

### Batch Download from File

Create a text file (e.g., `links.txt`) with one YouTube URL per line:

```
https://www.youtube.com/watch?v=video1
https://www.youtube.com/watch?v=video2
https://www.youtube.com/watch?v=video3
```

Then download all videos:

```bash
python youtube_downloader.py links.txt --format mp3
```

### Specify Output Directory

Save downloaded files to a custom directory:

```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --output ./my_downloads
```

## Command-Line Arguments

```
python youtube_downloader.py INPUT [OPTIONS]

Positional Arguments:
  INPUT                 YouTube link OR path to a text file containing multiple links

Optional Arguments:
  --format {mp3, mp4}   Download format (default: mp4)
  --output OUTPUT       Output directory (default: downloads)
  -h, --help           Show help message
```

## Example Usage Scenarios

### Scenario 1: Download Single MP4 Video
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=xyz123"
```
Output: Video saved to `downloads/video_title.mp4`

### Scenario 2: Download Multiple Videos as MP3
Create `playlist.txt`:
```
https://www.youtube.com/watch?v=link1
https://www.youtube.com/watch?v=link2
https://www.youtube.com/watch?v=link3
```

Run:
```bash
python youtube_downloader.py playlist.txt --format mp3 --output ./music
```
Output: Audio files saved to `music/` directory

### Scenario 3: Download to Custom Location
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=xyz123" --format mp4 --output /path/to/videos
```

## Requirements File

Create a `requirements.txt` file with the following dependencies:

```
yt-dlp==2024.12.13
```

Install with:
```bash
pip install -r requirements.txt
```

## Features

✅ **Single and Batch Downloads** - Download one video or multiple videos from a text file  
✅ **MP3 and MP4 Support** - Convert to audio (MP3) or keep as video (MP4)  
✅ **Custom Output Directory** - Specify where to save downloaded files  
✅ **Automatic File Naming** - Uses original YouTube video titles  
✅ **Error Handling** - Gracefully handles invalid URLs and network errors  
✅ **Simple CLI Interface** - Easy-to-use command-line arguments  

## Troubleshooting

### Issue: `FFmpeg not found`
**Solution**: Ensure FFmpeg is installed and added to your system PATH.
- **macOS**: `brew install ffmpeg`
- **Ubuntu**: `sudo apt-get install ffmpeg`
- **Windows**: Add FFmpeg to System Environment Variables after installation

### Issue: `Module 'yt_dlp' not found`
**Solution**: Install dependencies using pip:
```bash
pip install -r requirements.txt
```

### Issue: Download fails with 403 error
**Solution**: This may be a temporary YouTube blocking. Try:
1. Update yt-dlp: `pip install --upgrade yt-dlp`
2. Wait a few minutes and retry
3. Check if the video is publicly available

### Issue: Permission denied when saving files
**Solution**: Ensure the output directory exists and has write permissions:
```bash
mkdir -p downloads
chmod 755 downloads
```

### Issue: Incomplete downloads
**Solution**: Check your internet connection and available disk space. Retry the download.

## File Structure

```
youtube-downloader/
├── youtube_downloader.py    # Main application script
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── downloads/              # Default output directory (created on first run)
```

## System Requirements

- **Operating System**: macOS, Linux, or Windows
- **Python**: 3.8 or higher
- **RAM**: Minimum 2GB (for processing)
- **Disk Space**: Varies by video size (typically 50MB - 5GB per video)
- **Internet**: Stable connection required

## Notes

- Videos are automatically named using their YouTube titles
- MP3 files are encoded at 192 kbps by default
- The application creates the output directory automatically if it doesn't exist
- Large video batches may take time to process depending on internet speed

## Performance Tips

- Download during off-peak hours for faster speeds
- Use MP3 format for faster downloads (audio only)
- For batch downloads, consider using a wired internet connection
- Monitor disk space before downloading large videos

## Demo Video

Watch the demo of the application:

[![Demo Video](thumbnail.png)](https://youtu.be/fJlFUWs_Oqw)

## Legal Notice

This tool is for downloading content you have permission to download. Respect copyright laws and YouTube's terms of service. Only download videos for personal use or where you have explicit permission from the copyright holder.

**Developed by Ashween R**