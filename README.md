# betterSpace 🏠🌱

> **AI-Powered Sustainable Interior Design Platform**

betterSpace is an intelligent interior design assistant that uses Claude AI to analyze your living space and provide personalized, sustainable design recommendations. Visualize your eco-friendly design in an interactive 3D environment before making any purchases.

## 🎯 Problem We're Solving

Every year, millions of tons of furniture end up in landfills because people make poor design choices - buying furniture that doesn't fit, doesn't match their style, or doesn't work for their space. This creates massive environmental waste and financial loss. betterSpace uses AI to help users make informed, sustainable design decisions from the start, reducing waste and carbon footprint while creating beautiful, functional spaces.

## ✨ Solution Overview

betterSpace combines Claude AI's vision capabilities with interactive 3D visualization to:

- **Analyze** your room photos and floor plans using Claude AI
- **Recommend** personalized, sustainable furniture and design solutions
- **Visualize** your design in an interactive 3D environment
- **Plan** your space by dragging and arranging furniture before purchasing

## 🚀 Key Features

### 🤖 Claude AI Integration
- **Image Analysis**: Claude AI analyzes room photos to understand current layout, furniture, lighting, and space usage
- **Intelligent Recommendations**: Generates personalized design recommendations based on budget, style preferences, and sustainability priorities
- **Product Extraction**: Automatically parses recommended products from Claude's analysis for 3D placement

### 🏗️ 3D Visualization
- **Interactive 3D Rooms**: Automatically generates 3D environments from floor plans
- **Smart Furniture Placement**: AI places recommended furniture based on Claude's suggestions
- **Drag & Drop**: Intuitively move, rotate, and arrange furniture in real-time
- **Multiple Views**: Switch between outside orbit view and first-person walkthrough

### 🌱 Sustainability Focus
- **Eco-Friendly Recommendations**: Prioritizes sustainable materials (bamboo, reclaimed wood, recycled fabrics)
- **Energy Efficiency**: Suggests LED lighting and natural light optimization
- **Waste Reduction**: Helps users make informed choices to avoid furniture waste
- **Carbon Footprint**: Every recommendation considers environmental impact

## 🛠️ Tech Stack

### Backend
- **Python 3.8+**
- **Flask** - Web framework for API endpoints
- **Anthropic Claude API** (`claude-3-haiku-20240307`) - AI-powered image analysis and recommendations
- **Pillow (PIL)** - Image processing
- **python-dotenv** - Environment variable management
- **Werkzeug** - File upload handling

### Frontend
- **HTML5/CSS3** - Modern, responsive UI with green accent theme
- **JavaScript (ES6+)** - Interactive functionality and API integration
- **Three.js** - 3D graphics and rendering
- **Canvas API** - Floor plan image processing

### 3D Environment
- **Three.js** - 3D scene rendering
- **Raycasting** - Interactive furniture selection and movement
- **Custom Shaders** - Realistic materials and lighting

## 📋 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Node.js (for local development server, optional)
- Anthropic API key ([Get one here](https://console.anthropic.com/))

### Step 1: Clone the Repository
```bash
git clone <your-repo-url>
cd claudehackathon
```

### Step 2: Set Up Python Environment
```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables
Create a `.env` file in the root directory:
```bash
cp env.example .env
```

Edit `.env` and add your Anthropic API key:
```
ANTHROPIC_API_KEY=sk-ant-your-api-key-here
PORT=5000
```

### Step 4: Run the Application
```bash
# Start Flask server
python app.py

# Or specify a custom port
python app.py 5000
```

The application will be available at `http://localhost:5000`

### Step 5: Open in Browser
Navigate to `http://localhost:5000` in your web browser.

## 📖 Usage Guide

### 1. Upload Floor Plan
- Click the **"Floor Plan"** upload card
- Select a floor plan image (PNG, JPG, JPEG, GIF, or WEBP)
- Wait for "Uploaded" status confirmation

### 2. Upload Room Photos
- Click the **"Room Photos"** upload card
- Select 1-5 room photos showing your current space
- Multiple photos help Claude AI get a complete understanding

### 3. Set Design Preferences (Optional)
After uploading, specify:
- **Budget**: Low / Medium / High
- **Style**: Modern / Minimalist / Traditional / Eclectic / etc.
- **Priorities**: Sustainability / Cost / Aesthetics / Functionality

### 4. Get Recommendations
- Click **"Get Sustainable Design Recommendations"**
- Claude AI analyzes your photos and generates:
  - Room analysis
  - Design problems to fix
  - Sustainable recommendations
  - Detailed product list with dimensions

### 5. View Recommended Products
- Scroll to see the **Product Grid** with recommended eco-friendly items
- Each product shows category, name, and key details

### 6. Generate 3D Environment
- Click **"Generate 3D Environment"** button
- Wait for 3D room to load (based on your floor plan)
- Recommended furniture is automatically placed in the 3D scene

### 7. Interact with 3D Environment
- **Left-click + drag** (empty space): Rotate camera orbit
- **Left-click + drag** (furniture): Move furniture around
- **Mouse wheel**: Zoom in/out
- **Right-click + drag**: Alternative camera orbit
- **Click furniture**: Select for rotation or deletion

### 8. First-Person Mode
- Click **"👁️ Inside View"** button to enter first-person mode
- Use **WASD** keys to walk around
- **Left-click + drag** to look around
- Toggle back to outside view anytime

## 🤖 How We Used Claude API

### Image Analysis
Claude AI's vision capabilities analyze uploaded room photos to:
- Identify current furniture and layout
- Detect lighting issues
- Assess space utilization
- Recognize design problems

### Intelligent Recommendations
Claude generates comprehensive design recommendations including:
- **Room Analysis**: Detailed description of current state
- **Problem Identification**: Specific issues to address
- **Sustainable Solutions**: Eco-friendly alternatives
- **Product Recommendations**: Structured list with:
  - Category (Furniture, Lighting, Plants, Decor)
  - Name and description
  - Dimensions (for 3D placement)
  - Material information
  - Placement suggestions
  - Color/style details

### Structured Output Parsing
Our backend parses Claude's natural language responses into structured JSON for:
- Product extraction and categorization
- Automatic 3D furniture placement
- Product grid display
- Metadata for furniture rendering

### Prompt Engineering
We designed specialized prompts to ensure Claude provides:
- Detailed, actionable recommendations
- Structured product lists in specific format
- Sustainability-focused suggestions
- Practical placement guidance for 3D visualization

## 🏗️ Project Structure

```
claudehackathon/
├── app.py                      # Flask backend server
├── three_d_module.py           # 3D environment generation logic
├── main.py                     # Test/utility script
├── Room.html                   # Base 3D environment template
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (create from env.example)
├── templates/
│   └── index.html             # Main web interface
├── static/
│   ├── style.css              # Styling
│   ├── script.js              # Frontend JavaScript
│   ├── uploads/               # User-uploaded images
│   └── 3d-environments/       # Generated 3D environment HTML files
├── uploads/                    # Temporary file storage
└── README.md                   # This file
```

## 🎯 Challenges & Solutions

### Challenge 1: Parsing Unstructured AI Responses
**Problem**: Claude returns natural language recommendations, but we needed structured product data for 3D placement.

**Solution**: 
- Designed specific prompt format requirements
- Built robust parsing function (`parse_products_from_recommendations`) that handles multiple formats
- Implemented fallback parsing strategies for edge cases
- Added validation and error handling

### Challenge 2: 3D Environment Integration
**Problem**: Passing product data from Flask backend to Three.js frontend reliably.

**Solution**:
- Injected initialization data directly into generated HTML as JavaScript objects
- Used window global variables for data transfer
- Implemented retry logic in 3D environment for reliable product loading
- Added comprehensive console logging for debugging

### Challenge 3: Interactive 3D Controls
**Problem**: Balancing camera controls with furniture manipulation in the same interface.

**Solution**:
- Implemented priority system: furniture selection > camera rotation
- Used raycasting to detect furniture hover/selection
- Added visual feedback (cursor changes) for user guidance
- Separate controls for outside orbit view vs first-person mode

### Challenge 4: Sustainability Focus in Recommendations
**Problem**: Ensuring Claude consistently prioritizes eco-friendly solutions.

**Solution**:
- Designed comprehensive system prompts emphasizing sustainability
- Included specific examples of sustainable materials in prompts
- Structured prompts to explicitly request eco-friendly alternatives
- Added validation to check recommendation quality

## 🔮 Future Plans

### Short Term
- **Product Marketplace Integration**: Link recommendations to actual sustainable furniture retailers
- **Budget Calculator**: Real-time cost estimation for recommendations
- **Save/Load Designs**: Allow users to save and revisit designs
- **Social Sharing**: Share 3D designs with friends/family

### Medium Term
- **AR Preview**: Use device camera to overlay 3D furniture in real room
- **Material Carbon Footprint**: Show environmental impact metrics for each product
- **Style Transfer**: Generate realistic renders with different materials/colors
- **Multi-Room Support**: Design entire homes, not just single rooms

### Long Term
- **Community Marketplace**: Users can share and rate sustainable designs
- **AI Interior Designer Chat**: Conversational interface for design advice
- **Integration with Home Improvement Stores**: Direct purchase integration
- **Sustainability Impact Tracking**: Track waste reduction over time
- **Machine Learning**: Learn from user preferences to improve recommendations

## 👥 Team Members & Contributions

**[Your Name]** - Project Lead & Full-Stack Developer
- Backend API development and Claude AI integration
- 3D environment generation and integration
- Product parsing and data structure design
- Frontend UI/UX design

**[Team Member 2]** - [Role]
- [Specific contributions]

*Add all team members and their specific contributions*

## 🌟 Impact Potential

### Environmental Impact
- **Waste Reduction**: Helps users make informed choices, reducing furniture waste
- **Carbon Footprint**: Promotes sustainable materials and local sourcing
- **Energy Efficiency**: Recommends LED lighting and natural light optimization
- **Circular Economy**: Encourages upcycled and recycled furniture

### Social Impact
- **Accessibility**: Makes professional design advice accessible to everyone
- **Education**: Teaches sustainable design principles
- **Cost Savings**: Helps users avoid expensive mistakes
- **Time Efficiency**: Quick visualization saves weeks of planning

### Scalability
- Can serve millions of users with cloud infrastructure
- API-first design allows mobile app development
- Plugin architecture for retailer integrations
- Potential B2B applications for interior designers and real estate

## 📝 API Documentation

### POST `/api/analyze`
Analyzes room photos and generates design recommendations.

**Request:**
- Content-Type: `multipart/form-data`
- Fields:
  - `floor_plan`: Image file (required)
  - `room_photos`: Image file(s) (1-5, required)
  - `budget`: String (optional)
  - `style`: String (optional)
  - `priorities`: String (optional)

**Response:**
```json
{
  "success": true,
  "recommendations": "Detailed text recommendations...",
  "floor_plan_path": "/path/to/floorplan.png",
  "products": [
    {
      "category": "Furniture",
      "name": "Bamboo Coffee Table",
      "dimensions": "48\" x 24\" x 18\"",
      "material": "Reclaimed bamboo",
      "placement": "Center of room",
      "color_style": "Medium brown"
    }
  ],
  "style": "modern",
  "budget": "medium"
}
```

### POST `/api/create-3d-environment`
Generates a customized 3D environment with pre-placed furniture.

**Request:**
```json
{
  "floor_plan_path": "/path/to/floorplan.png",
  "products": [...],
  "style": "modern",
  "budget": "medium"
}
```

**Response:**
```json
{
  "success": true,
  "environment_id": "uuid-here",
  "environment_url": "/static/3d-environments/uuid-here.html"
}
```

## 🔒 Privacy & Ethics

- **Data Handling**: All uploaded images are temporarily stored and automatically deleted after analysis
- **API Keys**: Securely stored in environment variables, never exposed to frontend
- **User Privacy**: No user data is stored or shared
- **Responsible AI**: Claude API is used ethically for design assistance only
- **Bias Mitigation**: Recommendations consider diverse styles and budgets

## 🐛 Known Issues & Limitations

- Floor plan analysis is basic (uses image processing, not advanced AI)
- 3D furniture models are simple geometric shapes (not photorealistic)
- Product recommendations don't link to actual retailers yet
- No user accounts or saved designs
- Limited to single room design currently

## 📄 License

[Specify your license - MIT, Apache, etc.]

## 🙏 Acknowledgments

- **Anthropic** for Claude API and vision capabilities
- **Three.js** community for amazing 3D web graphics library
- **Flask** for lightweight, flexible web framework
- All open-source contributors whose libraries made this possible

## 📧 Contact & Links

- **GitHub Repository**: [Your repo URL]
- **Demo Video**: [YouTube/Vimeo link]
- **Devpost Submission**: [Devpost link]
- **Email**: [Your email]

---

**Built with ❤️ for a more sustainable future** 🌱

*Making beautiful, sustainable interior design accessible to everyone.*
