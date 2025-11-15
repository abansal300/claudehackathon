# 3D Room Designer with Claude AI

A web application that converts floor plans into 3D rooms and uses Claude AI to detect furniture from room photos.

## Setup

### Option 1: Using Local Proxy Server (Recommended)

1. Install Node.js dependencies:
```bash
npm install
```

2. Start the proxy server:
```bash
node server.js
```

3. Open `Room.html` in your browser at:
```
http://localhost:3000/Room.html
```

### Option 2: Direct File Access (CORS will block API calls)

If you open `Room.html` directly (file://), the Claude API calls will fail due to CORS restrictions. You must use the local server.

## Features

- Upload floor plans to detect walls and create 3D rooms
- Upload room photos - Claude AI analyzes and creates custom 3D furniture
- Drag and drop furniture to rearrange
- First-person and outside camera views
- Detailed 3D furniture models with realistic materials

## API Key

Enter your Claude API key using the 🔑 button in the header. The key is stored locally in your browser.

