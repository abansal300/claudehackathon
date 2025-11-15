# Video Production Guide for betterSpace Demo

## 🎬 Quick Start

### Option 1: Screen Recording with Narration (Recommended)
1. Open betterSpace in browser (`http://localhost:5000`)
2. Have demo materials ready:
   - Floor plan image
   - 2-3 room photos
   - Server running locally
3. Use QuickTime (Mac) or OBS Studio (Cross-platform)
4. Record screen + microphone simultaneously
5. Follow the script from `DEMO_SCRIPT.md`

### Option 2: Separate Audio Recording
1. Record screen actions first (silently)
2. Record audio separately (read script)
3. Sync audio with video in editing software
4. Add simple transitions if needed

## 📱 Screen Recording Tools

### macOS (Easiest)
**QuickTime Player** (Built-in)
1. Open QuickTime Player
2. File → New Screen Recording
3. Click record button (or Cmd+Control+Z)
4. Select screen area
5. Press Stop button when done
6. File is saved automatically

### Windows
**Game Bar** (Built-in)
1. Press `Win + G`
2. Click record button
3. Press `Win + Alt + R` to stop
4. File saved to Videos/Captures

**OBS Studio** (Free, Cross-platform)
1. Download from obsproject.com
2. Add "Display Capture" source
3. Add "Audio Input Capture" for microphone
4. Click "Start Recording"
5. More control but steeper learning curve

### Chrome Extension (Easiest for Beginners)
**Loom** (loom.com)
1. Install Chrome extension
2. Click extension icon
3. Choose screen + microphone
4. Click record
5. Automatic upload and sharing

## 🎤 Audio Setup

### Microphone Options
- **Headset mic**: Usually good enough
- **Built-in laptop mic**: Works but lower quality
- **External USB mic**: Best quality

### Audio Tips
- Record in quiet room
- Close windows (outside noise)
- Turn off notifications
- Test levels before recording
- Speak clearly and slightly slower than normal
- Pause briefly between major sections

### Audio Settings
- **Sample Rate**: 44.1 kHz (standard)
- **Bit Depth**: 16-bit (standard)
- **Volume**: 70-80% (not too loud, not too quiet)

## 📐 Screen Setup

### Browser Setup
1. Use full-screen mode (F11)
2. Close unnecessary tabs
3. Hide bookmarks bar (Cmd+Shift+B / Ctrl+Shift+B)
4. Use incognito mode (optional, cleaner)
5. Set browser zoom to 100% (Cmd+0 / Ctrl+0)

### Resolution
- **1920x1080**: Ideal if available
- **1280x720**: Minimum acceptable
- Match your screen resolution

### What to Show
- [ ] Clean browser window with betterSpace loaded
- [ ] Upload floor plan (clear, visible file selector)
- [ ] Upload room photos (multiple files)
- [ ] Show "Get Recommendations" button click
- [ ] Show loading/analyzing state
- [ ] Show recommendations appearing
- [ ] Show product grid
- [ ] Click "Generate 3D Environment"
- [ ] Show 3D room loading
- [ ] Show furniture automatically placed
- [ ] Drag furniture to move it
- [ ] Rotate camera (show orbit)
- [ ] Zoom in/out
- [ ] Final polished view

## ⏱️ Timing Strategy

### 60-Second Breakdown
- **0-10s**: Problem statement
- **10-15s**: Solution introduction
- **15-25s**: Upload and analysis demo
- **25-40s**: 3D visualization demo
- **40-50s**: Sustainability features
- **50-60s**: Impact and call to action

### Time-Saving Tips
1. **Pre-record slow parts**: API calls, loading screens
   - Record once, speed up slightly (1.1x-1.2x)
   - Use in multiple videos if needed

2. **Skip waiting**: Cut from "Click" directly to "Results"
   - No need to show full 2-3 second API wait

3. **Quick cuts**: Jump between major features
   - Smooth transitions, no jarring cuts

4. **Practice first**: Record a test run, time it
   - Refine timing before final recording

5. **Script timing**: Practice script out loud
   - Ensure it fits in 60 seconds
   - Adjust if too long/short

## 🎨 Editing Tips

### Basic Editing (Free Options)
**macOS: iMovie**
1. Import video
2. Trim start/end
3. Add simple transitions if needed
4. Adjust audio levels
5. Export as 1080p MP4

**Windows: Windows Video Editor**
1. Import video
2. Trim and split
3. Add simple effects
4. Export

**Online: Canva Video Editor**
1. Upload video
2. Trim and edit
3. Add captions
4. Export

### Advanced Editing (Optional)
- **Adobe Premiere Pro**: Professional (paid)
- **DaVinci Resolve**: Professional (free)
- **Final Cut Pro**: Mac only (paid)

### Simple Editing Checklist
- [ ] Trim dead time at start (1-2 seconds)
- [ ] Trim dead time at end (1-2 seconds)
- [ ] Ensure audio is clear
- [ ] Check video is under 60 seconds
- [ ] Add captions/subtitles (optional but helpful)
- [ ] Export as MP4 (1080p if possible)

## 📊 Video Specifications

### Format
- **Container**: MP4
- **Codec**: H.264 (most compatible)
- **Resolution**: 1920x1080 (1080p) or 1280x720 (720p)
- **Frame Rate**: 30fps (standard)
- **Aspect Ratio**: 16:9

### File Size
- Should be under 50MB (for easy upload)
- If larger, compress slightly

### Upload Platforms
- **YouTube** (Unlisted): Recommended
- **Vimeo**: Alternative
- **Devpost**: Direct upload (if supported)

## 🎯 What Judges Want to See

### Must-Have Shots
1. **Problem**: Brief context (room waste issue)
2. **Solution**: betterSpace interface
3. **Working Demo**: Actual upload → analysis → 3D view
4. **Key Feature**: Interactive 3D furniture placement
5. **Impact**: Sustainability focus

### Nice-to-Have
- Multiple furniture items placed
- Camera rotation showing 3D view
- Smooth animations
- Clear, polished UI
- Professional presentation

### Avoid
- Long loading screens (cut them)
- Bugs or errors (test beforehand)
- Unclear narration (speak clearly)
- Video over 60 seconds (automatic disqualification)
- Poor audio quality

## ✅ Pre-Recording Checklist

- [ ] Server running locally (`python app.py`)
- [ ] betterSpace opens in browser
- [ ] Floor plan image ready
- [ ] Room photos ready (2-3 images)
- [ ] API key configured
- [ ] Test full flow once (upload → analyze → 3D)
- [ ] Browser in full-screen mode
- [ ] Microphone tested and working
- [ ] Quiet environment
- [ ] Script reviewed and practiced
- [ ] Screen recording software ready
- [ ] Browser cache cleared (optional, for clean demo)

## 🚀 Recording Day Workflow

### Step 1: Setup (5 minutes)
1. Start Flask server
2. Open betterSpace in browser
3. Set up screen recording
4. Test microphone
5. Position browser window

### Step 2: Test Run (5 minutes)
1. Record a full demo once
2. Watch it back
3. Check timing (should be under 60s)
4. Note any issues
5. Adjust script if needed

### Step 3: Final Recording (10 minutes)
1. Reset browser (clear cache, fresh start)
2. Start recording
3. Follow script precisely
4. Keep movements smooth
5. Speak clearly
6. Stop recording

### Step 4: Quick Edit (5 minutes)
1. Import video
2. Trim start/end
3. Verify under 60 seconds
4. Check audio quality
5. Export MP4

### Step 5: Upload (5 minutes)
1. Upload to YouTube (unlisted) or Devpost
2. Test link works
3. Copy link to Devpost submission

**Total Time: ~30 minutes**

## 💡 Pro Tips

1. **Record multiple takes**: Don't worry about perfection on first try
2. **Keep it simple**: One polished demo beats multiple messy features
3. **Focus on core**: Upload → Analysis → 3D view (main flow)
4. **Practice timing**: Read script out loud with stopwatch
5. **Be confident**: You built something awesome, show it!
6. **Don't apologize**: No "sorry" or "this is a demo" - just show it working
7. **End strong**: Finish with clear call to action

## 🎬 Final Checklist

- [ ] Video is under 60 seconds
- [ ] Audio is clear and understandable
- [ ] Video shows problem and solution
- [ ] Key features are demonstrated
- [ ] Sustainability focus is clear
- [ ] Claude AI usage is evident
- [ ] Video is uploaded and link works
- [ ] Link added to Devpost submission

---

**You've got this! 🚀 Record with confidence and show the world your awesome project!**

