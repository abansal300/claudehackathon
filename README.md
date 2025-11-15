# betterSpace 🏠🌱

> AI-Powered Sustainable Interior Design Platform

betterSpace uses Claude AI to analyze your room photos and provide personalized, sustainable design recommendations. Visualize your eco-friendly design in an interactive 3D environment before making any purchases.

## 🎯 Problem

Millions of tons of furniture end up in landfills because people make poor design choices. betterSpace helps users make informed, sustainable design decisions from the start, reducing waste and carbon footprint.

## ✨ Solution

- **AI Analysis**: Claude AI analyzes room photos to understand layout, furniture, and space usage
- **Sustainable Recommendations**: Generates personalized eco-friendly design recommendations
- **3D Visualization**: Interactive 3D environment where you can drag and arrange furniture
- **Smart Placement**: AI automatically places recommended furniture in the 3D scene

## 🛠️ Tech Stack

- **Backend**: Python, Flask, Anthropic Claude API
- **Frontend**: HTML5, CSS3, JavaScript
- **3D**: Three.js for interactive 3D visualization

## 📖 Usage

1. **Upload Floor Plan**: Click the "Floor Plan" card and select an image
2. **Upload Room Photos**: Upload 1-5 photos of your current space
3. **Set Preferences**: Choose budget, style, and priorities (optional)
4. **Get Recommendations**: Click "Get Sustainable Design Recommendations"
5. **View 3D Environment**: Click "Generate 3D Environment" to visualize your design
6. **Interact**: Drag furniture to rearrange, rotate camera, zoom in/out

## 🤖 How We Used Claude API

Claude AI's vision capabilities analyze uploaded room photos to:
- Identify current furniture and layout
- Detect design problems and space issues
- Generate sustainable design recommendations
- Extract structured product data (furniture, lighting, plants) with dimensions and placement suggestions

Our backend parses Claude's natural language responses into structured JSON for automatic 3D furniture placement.

## 📁 Project Structure

```
claudehackathon/
├── app.py                 # Flask backend
├── three_d_module.py      # 3D environment generation
├── Room.html              # 3D environment template
├── templates/
│   └── index.html         # Main web interface
├── static/
│   ├── script.js          # Frontend JavaScript
│   └── style.css          # Styling
└── requirements.txt       # Python dependencies
```

## 🌱 Impact

- **Waste Reduction**: Helps users make informed choices, reducing furniture waste
- **Sustainability**: Promotes eco-friendly materials and energy-efficient solutions
- **Accessibility**: Makes professional design advice accessible to everyone
- **Visualization**: See your design before purchasing, avoiding costly mistakes
