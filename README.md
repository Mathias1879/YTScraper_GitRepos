# YouTube Repository Scraper

Automatically extract and catalog GitHub repositories mentioned in YouTube channel videos. Perfect for keeping track of trending repos shared in tech channels!

## Features

- 📺 Scrapes entire YouTube channels or specific number of videos
- 📝 Extracts GitHub repo links from video transcripts/subtitles
- ⭐ Fetches detailed repo information (stars, language, description, topics)
- 📊 Generates both Markdown and JSON catalogs
- 🔍 Tracks which videos mention which repositories
- 🚀 Easy to use CLI interface

## Installation

### 1. Install Python dependencies

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install yt-dlp beautifulsoup4 requests
```

### 2. Make the script executable (optional)

```bash
chmod +x yt_repo_scraper.py
```

## Usage

### Basic Usage

Scrape all videos from a channel:
```bash
python yt_repo_scraper.py "https://www.youtube.com/@channelname"
```

### Limit Number of Videos

Process only the 10 most recent videos:
```bash
python yt_repo_scraper.py "https://www.youtube.com/@channelname" --limit 10
```

### Custom Output Directory

```bash
python yt_repo_scraper.py "https://www.youtube.com/@channelname" --output ./my_catalogs
```

### Full Example

```bash
python yt_repo_scraper.py "https://www.youtube.com/@TechWithTim" --limit 20 --output ./tech_repos
```

## Output

The script generates two files in the output directory:

### 1. Markdown Catalog (`repo_catalog_TIMESTAMP.md`)

A human-readable catalog with:
- Repository names and links
- Descriptions
- Star counts and primary language
- Topics/tags
- Which videos mentioned each repo

### 2. JSON Data (`repo_data_TIMESTAMP.json`)

Machine-readable data for programmatic access:
```json
{
  "generated": "2024-01-15T10:30:00",
  "total_repos": 42,
  "repositories": {
    "owner/repo": {
      "name": "owner/repo",
      "url": "https://github.com/owner/repo",
      "description": "...",
      "stars": 1234,
      "language": "Python",
      "topics": ["ai", "machine-learning"]
    }
  },
  "video_mapping": {...}
}
```

## Example Channels

Some great channels that frequently share GitHub repos:

- **Fireship** - `@Fireship`
- **TechWorld with Nana** - `@TechWorldwithNana`
- **NetworkChuck** - `@NetworkChuck`
- **Traversy Media** - `@TraversyMedia`
- **The Primeagen** - `@ThePrimeagen`

## How It Works

1. **Channel Scraping**: Uses `yt-dlp` to fetch all video URLs from the channel
2. **Transcript Extraction**: Downloads available subtitles/transcripts (auto-generated or manual)
3. **Link Extraction**: Parses transcripts for GitHub repository URLs using regex
4. **Repo Scraping**: Fetches detailed information from GitHub for each repo
5. **Catalog Generation**: Creates organized Markdown and JSON catalogs

## Tips

- **Rate Limiting**: The script includes delays between requests to be respectful to YouTube and GitHub servers
- **Transcript Availability**: Not all videos have transcripts. The script will skip videos without them
- **Large Channels**: For channels with hundreds of videos, use `--limit` to test first
- **GitHub Rate Limits**: GitHub may rate limit if scraping too many repos. The script handles this gracefully

## Troubleshooting

### "No transcript available"
Some videos don't have subtitles. Try enabling auto-generated captions on your own videos if you control the channel.

### "Could not fetch details" for repos
The repository might be:
- Deleted or renamed
- Private
- Temporarily unavailable
- Rate limited by GitHub

### Missing dependencies
Ensure all packages are installed:
```bash
pip install --upgrade yt-dlp beautifulsoup4 requests
```

## Advanced Usage

### Filter by Date (Coming Soon)
Future enhancement to scrape only videos from specific date ranges.

### Custom Patterns (Coming Soon)
Add support for other code hosting platforms (GitLab, Bitbucket, etc.)

## Contributing

Feel free to enhance the script! Some ideas:
- Add GitLab/Bitbucket support
- Implement GitHub API for better rate limiting
- Add video date filtering
- Export to different formats (CSV, SQLite, etc.)

## License

MIT License - Feel free to use and modify!

---

Built for efficiently cataloging repositories from YouTube tech channels 🚀
