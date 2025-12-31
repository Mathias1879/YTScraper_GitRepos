# Troubleshooting Guide

## Problem: "No repos found" for all videos

This is the most common issue and has several potential causes:

### Cause 1: Missing JavaScript Runtime (MOST COMMON)

**Symptoms:**
```
WARNING: No supported JavaScript runtime could be found
No repos found
```

**Solution:**
Install Node.js:
```bash
./install_nodejs.sh
```

Or install manually:
```bash
brew install node
```

Or install Deno (alternative):
```bash
brew install deno
```

**Why this matters:** yt-dlp needs a JavaScript runtime to extract YouTube transcripts. Without it, we can only get video descriptions, which often don't contain repo links.

### Cause 2: Videos Don't Contain Repo Links in Text

**Symptoms:**
- Script runs without errors
- "No repos found" but no warnings

**Explanation:** 
Some videos only mention repos verbally without including them in:
- Video description
- Transcript/subtitles

**Solution:**
- Try a different channel that includes links in descriptions
- Use `--verbose` flag to see what text is being extracted
- Manually check a few videos to verify they have repo links

**Test a video manually:**
```bash
python3 yt_repo_scraper.py "CHANNEL_URL" --limit 1 --verbose
```

### Cause 3: Transcript Unavailable

**Symptoms:**
- Node.js installed
- Still getting "No repos found"

**Possible reasons:**
- Video has subtitles disabled
- Subtitles not in English
- Channel owner disabled auto-captions

**Solution:**
Videos MUST have either:
- Manual subtitles/captions, OR
- Auto-generated captions enabled

The scraper will fall back to descriptions when transcripts aren't available.

## Problem: "Some web_safari client formats have been skipped"

**Severity:** ⚠️ Warning only (not critical)

**Explanation:** YouTube API changes - doesn't affect our script since we're not downloading videos.

**Action:** Ignore this warning

## Problem: "ffmpeg not found"

**Severity:** ⚠️ Warning only (not critical for us)

**Explanation:** ffmpeg is needed for video downloads, but we only extract text.

**Action:** Ignore this warning (or install with `brew install ffmpeg` if you want)

## Problem: Script finds repos but can't fetch GitHub details

**Symptoms:**
```
[1/5] owner/repo...
  ⚠️  Could not fetch details (may be deleted/private)
```

**Possible causes:**
1. Repository was deleted/renamed
2. Repository is private
3. GitHub rate limiting (too many requests)
4. Network connectivity issues

**Solutions:**
- **Rate limiting:** Add longer delays between requests
- **Private repos:** No fix (they're not publicly accessible)
- **Network issues:** Check your internet connection

**Modify delay in code:**
In `yt_repo_scraper.py`, line ~225:
```python
time.sleep(5)  # Increase from 2 to 5 seconds
```

## Problem: Installation issues

### "pip install fails"

**Try:**
```bash
pip3 install --upgrade pip
pip3 install -r requirements.txt
```

### "Module not found" after install

**Check which Python you're using:**
```bash
which python3
which pip3
```

**Make sure they match:**
```bash
python3 -m pip install -r requirements.txt
```

## Testing & Debugging

### Step 1: Verify Installation
```bash
python3 test_install.py
```

This checks:
- Python version
- All dependencies
- Regex patterns

### Step 2: Test with Verbose Mode
```bash
python3 yt_repo_scraper.py "CHANNEL_URL" --limit 3 --verbose
```

This shows:
- Exactly what text is extracted
- Which repos are found
- Detailed error messages

### Step 3: Check a Known-Good Channel

Test with a channel that definitely has repo links:
```bash
python3 yt_repo_scraper.py "https://www.youtube.com/@Fireship" --limit 5
```

If this works, the script is fine - your target channel might not have links.

## Advanced Debugging

### Extract Just Descriptions (No Transcripts)

Modify `get_video_info()` in the script to only use descriptions:
```python
# Comment out transcript extraction
# Just use: return {'description': description, 'transcript': ''}
```

### Manual Transcript Check

Use yt-dlp directly to see if transcripts are available:
```bash
yt-dlp --list-subs "VIDEO_URL"
```

### Check Video Description

Use yt-dlp to get just the description:
```bash
yt-dlp --get-description "VIDEO_URL"
```

## Known Issues

### Issue: YouTube API Changes

**Status:** Ongoing

**Impact:** yt-dlp warnings about SABR streaming

**Workaround:** None needed - doesn't affect text extraction

### Issue: Rate Limiting

**When:** Scraping 50+ repos in one session

**Impact:** GitHub may temporarily block requests

**Workaround:** 
- Use `--limit` to process fewer videos
- Run script in batches
- Increase delay in code (see above)

## Getting Help

If none of these solutions work:

1. **Verify the channel actually has repo links:**
   - Manually check 2-3 recent videos
   - Look in description and transcripts
   - Some channels only show repos on screen

2. **Collect debug info:**
   ```bash
   python3 yt_repo_scraper.py "CHANNEL_URL" --limit 1 --verbose > debug.log 2>&1
   ```

3. **Check the output:**
   - Do videos have descriptions? 
   - Are transcripts available?
   - What text is being searched?

## Quick Fixes Summary

| Problem | Quick Fix |
|---------|-----------|
| No JS runtime | `./install_nodejs.sh` |
| No repos found | Use `--verbose` to debug |
| Rate limited | Increase `time.sleep()` values |
| Can't install | Use `python3 -m pip install` |
| ffmpeg warning | Ignore (not needed) |
| SABR warning | Ignore (not needed) |

## Still Having Issues?

The script works best with channels that:
- Include GitHub links in video descriptions
- Have subtitles/captions enabled
- Regularly share code repositories

Some tech YouTubers only show repos on screen without text links - the script can't extract those.
