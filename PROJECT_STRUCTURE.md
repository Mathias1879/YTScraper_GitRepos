# Project Structure

```
YTscraper/
├── yt_repo_scraper.py      # Main scraper script (executable)
├── requirements.txt         # Python dependencies
├── README.md               # Full documentation
├── setup.sh                # Quick setup script (executable)
├── test_install.py         # Installation validation (executable)
├── examples.py             # Usage examples (executable)
├── .gitignore             # Git ignore rules
└── output/                 # Generated catalogs (created at runtime)
    ├── repo_catalog_*.md   # Markdown catalogs
    └── repo_data_*.json    # JSON data files
```

## File Descriptions

### Core Files

**yt_repo_scraper.py**
- Main application script
- Handles YouTube scraping, transcript extraction, GitHub repo fetching
- CLI interface with argparse
- Generates both Markdown and JSON outputs

**requirements.txt**
- Lists all Python package dependencies
- yt-dlp (YouTube downloader)
- beautifulsoup4 (HTML parsing)
- requests (HTTP requests)

### Setup & Testing

**setup.sh**
- Automated setup script
- Checks Python/pip installation
- Installs all dependencies
- Shows usage examples

**test_install.py**
- Validates installation
- Tests dependency availability
- Demonstrates regex pattern matching
- Shows quick start examples

### Documentation

**README.md**
- Comprehensive documentation
- Installation instructions
- Usage examples
- Feature overview
- Troubleshooting guide

**examples.py**
- Programmatic usage examples
- Shows how to use the scraper as a library
- Includes data analysis examples

### Configuration

**.gitignore**
- Excludes Python cache files
- Excludes output directories
- Excludes IDE and OS files

## Quick Start

1. **Setup**
   ```bash
   ./setup.sh
   ```

2. **Test installation**
   ```bash
   python3 test_install.py
   ```

3. **Run your first scrape**
   ```bash
   python3 yt_repo_scraper.py 'https://www.youtube.com/@Fireship' --limit 10
   ```

4. **Check output**
   ```bash
   ls -lh output/
   ```

## Development Workflow

### Adding New Features

1. Modify `yt_repo_scraper.py`
2. Test with `test_install.py`
3. Update `README.md` with new features
4. Add examples to `examples.py` if needed

### Testing Changes

```bash
# Test with small sample
python3 yt_repo_scraper.py 'CHANNEL_URL' --limit 5

# Validate output
cat output/repo_catalog_*.md
```

### Analyzing Results

Use the programmatic interface:
```python
from yt_repo_scraper import GitHubRepoExtractor
extractor = GitHubRepoExtractor("./output")
# Your custom processing...
```

## Output Structure

### Markdown Catalog Format
```markdown
# GitHub Repository Catalog
Generated: YYYY-MM-DD HH:MM:SS
Total Repositories: N

---

## [owner/repo](https://github.com/owner/repo)
Description of the repository

⭐ Stars: 1,234 | Language: Python
Topics: ai, machine-learning, pytorch

Mentioned in: [Video Title](video_url)

---
```

### JSON Data Format
```json
{
  "generated": "ISO-timestamp",
  "total_repos": N,
  "repositories": {
    "owner/repo": {
      "name": "owner/repo",
      "url": "https://github.com/owner/repo",
      "description": "...",
      "stars": 1234,
      "language": "Python",
      "topics": ["tag1", "tag2"]
    }
  },
  "video_mapping": {
    "Video Title": {
      "url": "video_url",
      "repos": ["owner/repo1", "owner/repo2"]
    }
  }
}
```

## Maintenance

### Updating Dependencies
```bash
pip install --upgrade yt-dlp beautifulsoup4 requests
```

### Cleaning Output
```bash
rm -rf output/*
```

### Git Integration
```bash
git init
git add .
git commit -m "Initial commit"
```

## Future Enhancements

- [ ] Support for GitLab and Bitbucket
- [ ] Date-based filtering for videos
- [ ] GitHub API integration (better rate limits)
- [ ] Export to CSV and SQLite
- [ ] Web UI for browsing catalogs
- [ ] Scheduled automatic scraping
- [ ] Repo comparison and trending analysis
