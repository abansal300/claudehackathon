# How to Use Claude API with This App (No Node.js Required!)

## 🔑 How the API Key Works

1. **You enter your API key** in the app (click 🔑 API Key button)
2. **Your browser** sends the request to the Python proxy server (localhost:8000)
3. **The proxy server** adds your API key to the request
4. **The proxy server** calls Claude API with your key
5. **Response comes back** through the proxy to your browser

## 🚀 Step-by-Step Instructions

### Step 1: Start the Python Proxy Server
```bash
python proxy.py
```

You should see:
```
🚀 Python CORS Proxy Server
📍 Server running at: http://localhost:8000
📖 Open your app at: http://localhost:8000/Room.html
```

**Note:** Python comes pre-installed on most computers. If you get "python not found", try `python3` instead.

### Step 2: Open the App
**IMPORTANT:** Open this URL in your browser:
```
http://localhost:8000/Room.html
```

**DO NOT** open the file directly (file://) - it won't work!

### Step 3: Enter Your API Key
1. Click the 🔑 **API Key** button
2. Paste your Claude API key
3. Click Save

### Step 4: Upload a Room Photo
1. Click 🪑 **Add Furniture**
2. Upload a photo of a room
3. Wait for Claude to analyze it
4. Furniture will appear in the 3D room!

## ❓ Why Do We Need a Proxy Server?

**The Problem:**
- Browsers block direct API calls to external services (CORS security)
- Claude API doesn't allow direct browser requests
- Your API key can't be sent directly from the browser

**The Solution:**
- The Python proxy server runs on YOUR computer (localhost:8000)
- It's not blocked by CORS because it's on the same origin
- The server safely forwards your API key to Claude

## 🐛 Troubleshooting

### "CORS Error" or "Cannot connect"
- ✅ Make sure `python proxy.py` is running
- ✅ Open `http://localhost:8000/Room.html` (NOT file://)
- ✅ Check terminal for error messages

### "python: command not found"
- ✅ Try `python3 proxy.py` instead
- ✅ Or install Python from python.org

### "API key is required"
- ✅ Click 🔑 API Key button and enter your key
- ✅ Make sure you saved it

### "Cannot connect to proxy server"
- ✅ Check if `python proxy.py` is running
- ✅ Look for "🚀 Python CORS Proxy Server" message
- ✅ Make sure you're on `http://localhost:8000/Room.html`

### "Port 8000 is already in use"
- ✅ Another server might be running on port 8000
- ✅ Close the other server
- ✅ Or change PORT in proxy.py to a different number (like 8001)

## 📝 Summary

1. Run: `python proxy.py` (or `python3 proxy.py`)
2. Open: `http://localhost:8000/Room.html`
3. Enter API key
4. Upload photo
5. Done! 🎉

## 🆚 Python vs Node.js

**This app uses Python** - no npm or Node.js needed!

- ✅ Python comes pre-installed on most systems
- ✅ No package installation required
- ✅ Just run `python proxy.py` and go!

If you prefer Node.js, you can use `server.js` instead, but Python is simpler!
