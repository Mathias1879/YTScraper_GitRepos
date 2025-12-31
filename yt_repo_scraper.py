#!/usr/bin/env python3
"""
YouTube Repository Scraper - FIXED VERSION
Extracts GitHub repositories mentioned in YouTube channel videos
Now includes video description scraping as fallback!
"""

import json
import re
import sys
import argparse
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Set
from urllib.parse import urlparse
import time

try:
    import yt_dlp
    from bs4 import BeautifulSoup
    import requests
except ImportError:
    print("Missing required packages. Install with:")
    print("pip install yt-dlp beautifulsoup4 requests")
    sys.exit(1)


class GitHubRepoExtractor:
    """Extracts and catalogs GitHub repositories from YouTube videos."""
    
    def __init__(self, output_dir: Path, verbose: bool = False):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.repos_found = {}
        self.verbose = verbose
        self.github_pattern = re.compile(
            r'(?:https?://)?(?:www\.)?github\.com/([a-zA-Z0-9_-]+/[a-zA-Z0-9_.-]+)',
            re.IGNORECASE
        )
        self.check_js_runtime()
        
    def check_js_runtime(self):
        """Check if a JavaScript runtime is available."""
        try:
            import subprocess
            # Check for Node.js
            result = subprocess.run(['node', '--version'], 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=2)
            if result.returncode == 0:
                print(f"✅ Node.js found: {result.stdout.strip()}")
                return True
        except:
            pass
            
        try:
            # Check for Deno
            result = subprocess.run(['deno', '--version'], 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=2)
            if result.returncode == 0:
                print(f"✅ Deno found: {result.stdout.strip().split()[0]}")
                return True
        except:
            pass
        
        print("⚠️  No JavaScript runtime found (Node.js or Deno)")
        print("   Transcripts may not be available.")
        print("   Will attempt to use video descriptions instead.")
        print("\n   To install:")
        print("   - Node.js: brew install node")
        print("   - Deno: brew install deno")
        return False
        
    def get_channel_videos(self, channel_url: str, limit: int = None) -> List[Dict]:
        """Fetch all videos from a YouTube channel."""
        print(f"Fetching videos from channel: {channel_url}")
        
        ydl_opts = {
            'quiet': not self.verbose,
            'extract_flat': True,
            'playlistend': limit,
            'ignoreerrors': True,
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                result = ydl.extract_info(channel_url, download=False)
                
                if 'entries' in result:
                    videos = result['entries']
                    print(f"Found {len(videos)} videos\n")
                    return videos
                else:
                    print("No videos found in channel")
                    return []
        except Exception as e:
            print(f"Error fetching channel videos: {e}")
            return []
    
    def get_video_info(self, video_url: str) -> Dict[str, str]:
        """Get video description and transcript (if available)."""
        ydl_opts = {
            'quiet': not self.verbose,
            'skip_download': True,
            'writesubtitles': True,
            'writeautomaticsub': True,
            'subtitleslangs': ['en'],
            'ignoreerrors': True,
        }
        
        video_text = {
            'description': '',
            'transcript': ''
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(video_url, download=False)
                
                # Get description (this is more reliable)
                description = info.get('description', '')
                if description:
                    video_text['description'] = description
                    if self.verbose:
                        print(f"    Got description ({len(description)} chars)")
                
                # Try to get subtitles (may fail without JS runtime)
                subtitles = info.get('subtitles', {}).get('en', [])
                auto_subtitles = info.get('automatic_captions', {}).get('en', [])
                
                subs = subtitles if subtitles else auto_subtitles
                
                if subs:
                    for sub in subs:
                        if 'url' in sub:
                            try:
                                response = requests.get(sub['url'], timeout=10)
                                if response.status_code == 200:
                                    text = self._clean_subtitle_text(response.text)
                                    video_text['transcript'] = text
                                    if self.verbose:
                                        print(f"    Got transcript ({len(text)} chars)")
                                    break
                            except:
                                continue
                
                return video_text
                
        except Exception as e:
            if self.verbose:
                print(f"  Warning: Error getting video info: {e}")
            return video_text
    
    def _clean_subtitle_text(self, subtitle_content: str) -> str:
        """Extract plain text from subtitle files (VTT/SRT format)."""
        lines = subtitle_content.split('\n')
        text_lines = []
        
        for line in lines:
            # Skip timing lines and metadata
            if '-->' in line or line.startswith('WEBVTT') or line.isdigit():
                continue
            if line.strip():
                # Remove HTML tags if present
                clean_line = re.sub(r'<[^>]+>', '', line)
                text_lines.append(clean_line.strip())
        
        return ' '.join(text_lines)
    
    def extract_github_repos(self, text: str) -> Set[str]:
        """Extract unique GitHub repository URLs from text."""
        matches = self.github_pattern.findall(text)
        repos = set()
        for match in matches:
            repo = match.rstrip('.git').rstrip('/')
            # Filter out obviously invalid repos
            if len(repo) > 3 and '/' in repo:
                repos.add(repo)
        return repos
    
    def scrape_github_repo(self, repo_path: str) -> Dict:
        """Scrape details from a GitHub repository."""
        url = f"https://github.com/{repo_path}"
        
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers, timeout=15)
            
            if response.status_code == 404:
                return None
            
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            repo_info = {
                'name': repo_path,
                'url': url,
                'description': '',
                'stars': 0,
                'language': '',
                'topics': [],
                'last_updated': ''
            }
            
            # Get description
            desc_elem = soup.find('p', class_=lambda x: x and 'f4' in x)
            if desc_elem:
                repo_info['description'] = desc_elem.get_text(strip=True)
            
            # Get stars
            stars_elem = soup.find('span', id='repo-stars-counter-star')
            if stars_elem:
                stars_text = stars_elem.get_text(strip=True)
                if 'k' in stars_text.lower():
                    stars_text = stars_text.lower().replace('k', '')
                    repo_info['stars'] = int(float(stars_text) * 1000)
                else:
                    repo_info['stars'] = int(stars_text.replace(',', ''))
            
            # Get primary language
            lang_elem = soup.find('span', {'itemprop': 'programmingLanguage'})
            if lang_elem:
                repo_info['language'] = lang_elem.get_text(strip=True)
            
            # Get topics/tags
            topics = soup.find_all('a', class_=lambda x: x and 'topic-tag' in x)
            repo_info['topics'] = [t.get_text(strip=True) for t in topics[:10]]
            
            # Get README preview if available
            readme = soup.find('article', class_=lambda x: x and 'markdown-body' in x)
            if readme:
                first_para = readme.find('p')
                if first_para and not repo_info['description']:
                    repo_info['description'] = first_para.get_text(strip=True)[:300]
            
            return repo_info
            
        except Exception as e:
            if self.verbose:
                print(f"  Error scraping {repo_path}: {e}")
            return None
    
    def process_channel(self, channel_url: str, video_limit: int = None):
        """Main processing function to scrape a channel."""
        print(f"\n{'='*60}")
        print(f"Starting YouTube Repository Scraper")
        print(f"{'='*60}\n")
        
        videos = self.get_channel_videos(channel_url, video_limit)
        
        if not videos:
            print("No videos found. Exiting.")
            return
        
        print(f"Processing {len(videos)} videos...\n")
        
        all_repos = set()
        video_repos = {}
        
        for idx, video in enumerate(videos, 1):
            video_id = video.get('id')
            video_title = video.get('title', 'Unknown')
            video_url = f"https://www.youtube.com/watch?v={video_id}"
            
            print(f"[{idx}/{len(videos)}] {video_title[:60]}...")
            
            # Get video info (description + transcript)
            video_info = self.get_video_info(video_url)
            
            # Combine description and transcript
            combined_text = video_info['description'] + ' ' + video_info['transcript']
            
            if not combined_text.strip():
                print("  ⚠️  No description or transcript available")
                continue
            
            # Extract GitHub repos
            repos = self.extract_github_repos(combined_text)
            
            if repos:
                print(f"  ✅ Found {len(repos)} repo(s)")
                if self.verbose:
                    for repo in repos:
                        print(f"     - {repo}")
                all_repos.update(repos)
                video_repos[video_title] = {
                    'url': video_url,
                    'repos': list(repos)
                }
            else:
                print("  ❌ No repos found")
            
            time.sleep(1)
        
        print(f"\n{'='*60}")
        print(f"Found {len(all_repos)} unique repositories")
        print(f"{'='*60}\n")
        
        if not all_repos:
            print("⚠️  No repositories found in any videos!")
            print("\nPossible reasons:")
            print("  - Videos don't mention GitHub repos in descriptions")
            print("  - Transcripts unavailable (install Node.js or Deno)")
            print("  - Repos mentioned verbally but not in text")
            return
        
        # Scrape GitHub for details
        print("Fetching repository details from GitHub...\n")
        
        for idx, repo in enumerate(sorted(all_repos), 1):
            print(f"[{idx}/{len(all_repos)}] {repo}...")
            
            repo_info = self.scrape_github_repo(repo)
            
            if repo_info:
                self.repos_found[repo] = repo_info
                print(f"  ⭐ {repo_info['stars']:,} stars | {repo_info['language']}")
            else:
                print("  ⚠️  Could not fetch details (may be deleted/private)")
            
            time.sleep(2)
        
        # Generate catalog
        self.generate_catalog(video_repos)
        
        print(f"\n{'='*60}")
        print(f"✅ Catalog generated successfully!")
        print(f"   Found {len(self.repos_found)} valid repositories")
        print(f"{'='*60}\n")
    
    def generate_catalog(self, video_repos: Dict):
        """Generate a markdown catalog of all repositories found."""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        catalog_path = self.output_dir / f"repo_catalog_{timestamp}.md"
        json_path = self.output_dir / f"repo_data_{timestamp}.json"
        
        # Sort repos by stars (descending)
        sorted_repos = sorted(
            self.repos_found.items(),
            key=lambda x: x[1]['stars'],
            reverse=True
        )
        
        # Generate Markdown
        with open(catalog_path, 'w', encoding='utf-8') as f:
            f.write("# GitHub Repository Catalog\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"Total Repositories: {len(self.repos_found)}\n\n")
            f.write("---\n\n")
            
            # Write repository details
            for repo_name, info in sorted_repos:
                f.write(f"## [{repo_name}]({info['url']})\n\n")
                
                if info['description']:
                    f.write(f"{info['description']}\n\n")
                
                f.write(f"**⭐ Stars:** {info['stars']:,}")
                
                if info['language']:
                    f.write(f" | **Language:** {info['language']}")
                
                f.write("\n\n")
                
                if info['topics']:
                    f.write(f"**Topics:** {', '.join(info['topics'])}\n\n")
                
                # Find which videos mentioned this repo
                mentioning_videos = []
                for video_title, video_data in video_repos.items():
                    if repo_name in video_data['repos']:
                        mentioning_videos.append(f"[{video_title}]({video_data['url']})")
                
                if mentioning_videos:
                    f.write(f"**Mentioned in:** {mentioning_videos[0]}")
                    if len(mentioning_videos) > 1:
                        f.write(f" (+{len(mentioning_videos)-1} more)")
                    f.write("\n\n")
                
                f.write("---\n\n")
        
        # Save JSON data
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump({
                'generated': datetime.now().isoformat(),
                'total_repos': len(self.repos_found),
                'repositories': self.repos_found,
                'video_mapping': video_repos
            }, f, indent=2)
        
        print(f"\n📄 Markdown catalog: {catalog_path}")
        print(f"📊 JSON data: {json_path}")


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description='Extract and catalog GitHub repositories from YouTube channels',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Scrape all videos from a channel
  python yt_repo_scraper.py https://www.youtube.com/@channelname
  
  # Scrape only the 10 most recent videos
  python yt_repo_scraper.py https://www.youtube.com/@channelname --limit 10
  
  # Specify custom output directory
  python yt_repo_scraper.py https://www.youtube.com/@channelname --output ./my_catalogs
  
  # Enable verbose output for debugging
  python yt_repo_scraper.py https://www.youtube.com/@channelname --verbose
        """
    )
    
    parser.add_argument(
        'channel_url',
        help='YouTube channel URL (e.g., https://www.youtube.com/@channelname)'
    )
    
    parser.add_argument(
        '-l', '--limit',
        type=int,
        help='Limit number of videos to process (default: all videos)'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        default='./output',
        help='Output directory for catalogs (default: ./output)'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output for debugging'
    )
    
    args = parser.parse_args()
    
    # Validate channel URL
    if 'youtube.com' not in args.channel_url:
        print("Error: Please provide a valid YouTube channel URL")
        sys.exit(1)
    
    # Create extractor and process
    extractor = GitHubRepoExtractor(args.output, verbose=args.verbose)
    extractor.process_channel(args.channel_url, args.limit)


if __name__ == '__main__':
    main()
