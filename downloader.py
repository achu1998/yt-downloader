import argparse
import os
import yt_dlp

def download_videos(links, output_format, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    if output_format == "mp3":
        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": f"{output_dir}/%(title)s.%(ext)s",
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ],
        }
    else:  # mp4
        ydl_opts = {
            "format": "bestvideo+bestaudio/best",
            "outtmpl": f"{output_dir}/%(title)s.%(ext)s",
            "merge_output_format": "mp4",
        }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for link in links:
            print(f"Downloading: {link}")
            ydl.download([link])

def parse_links(input_value):
    if os.path.isfile(input_value):
        with open(input_value, "r") as f:
            return [line.strip() for line in f if line.strip()]
    else:
        return [input_value]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="YouTube MP3/MP4 Downloader")
    parser.add_argument(
        "input",
        help="YouTube link OR path to a text file containing multiple links",
    )
    parser.add_argument(
        "--format",
        choices=["mp3", "mp4"],
        default="mp4",
        help="Download format (mp3 or mp4)",
    )
    parser.add_argument(
        "--output",
        default="downloads",
        help="Output directory",
    )

    args = parser.parse_args()
    links = parse_links(args.input)

    download_videos(links, args.format, args.output)
