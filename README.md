# 🌱 EcoDesign AI - Sustainable Interior Design Assistant

**Building Tomorrow: AI Solutions for a Resilient World**

An AI-powered sustainable interior design assistant that analyzes floor plans and room photos to provide personalized, eco-friendly design recommendations using Claude AI's vision capabilities.

## 🎯 Problem We're Solving

Interior design is a $150+ billion industry, but traditional design services are expensive, inaccessible, and often prioritize aesthetics over sustainability. Many homeowners want to make eco-friendly choices but lack the expertise to:
- Identify sustainable furniture and materials
- Optimize space for energy efficiency
- Choose low-impact design solutions that align with their budget
- Understand the environmental impact of their design choices

## 💡 Our Solution

EcoDesign AI leverages Claude AI's advanced vision capabilities to analyze uploaded floor plans and room photos, then provides comprehensive sustainable interior design recommendations including:

- **Eco-friendly furniture suggestions** (reclaimed wood, bamboo, recycled materials)
- **Sustainable material recommendations** (low-VOC paints, renewable flooring)
- **Energy-efficient lighting solutions** (LED optimization, natural light enhancement)
- **Layout optimization** for better space utilization and energy flow
- **Budget-conscious sustainable options** with DIY alternatives
- **Environmental impact assessments** (carbon footprint reduction, energy savings)

## 🚀 Features

- 📸 **Image Analysis**: Upload floor plans and multiple room photos
- 🎨 **Personalized Recommendations**: Customized based on budget, style preferences, and priorities
- 🌍 **Sustainability Focus**: Every recommendation prioritizes environmental impact
- 💰 **Budget Options**: Solutions for every price range
- 📊 **Comprehensive Reports**: Detailed analysis with actionable next steps
- 🎯 **Multi-Style Support**: Works with modern, minimalist, rustic, industrial, and more

## 🛠️ Tech Stack

- **Backend**: Python 3.8+, Flask
- **AI/ML**: Anthropic Claude API (Claude 3.5 Sonnet with vision capabilities)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Image Processing**: Pillow (PIL)
- **Environment Management**: python-dotenv

## 📦 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- Anthropic API key ([Get one here](https://console.anthropic.com))

### Step 1: Clone the Repository

```bash
git clone <your-repo-url>
cd claudehackathon
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables

1. Copy the example environment file:
   ```bash
   cp env.example .env
   ```

2. Edit `.env` and add your Anthropic API key:
   ```
   ANTHROPIC_API_KEY=sk-ant-your-api-key-here
   ```

### Step 4: Test Your API Key (Recommended)

Before running the full application, test that your API key works:

```bash
python test_api_key.py
```

This will verify your API key is configured correctly and can make API calls.

### Step 5: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

**Note:** You can also test your API key via the web interface by visiting `http://localhost:5000/api/test` after starting the server.

## 📖 Usage Guide

1. **Upload Your Space**:
   - Upload a single floor plan image (PNG, JPG, JPEG, GIF, or WEBP)
   - Upload 1-5 photos of your rooms

2. **Set Preferences**:
   - Choose your budget range (Low, Medium, High)
   - Select your preferred style (Modern, Minimalist, Rustic, etc.)
   - Specify priorities (e.g., sustainability, functionality, aesthetics)

3. **Get Recommendations**:
   - Click "Get Sustainable Design Recommendations"
   - Wait for Claude AI to analyze your images (typically 30-60 seconds)
   - Review comprehensive recommendations with actionable steps

4. **Review & Implement**:
   - Read through the detailed analysis
   - Follow prioritized next steps
   - Save recommendations for reference

## 🎨 How We Used Claude API

We leverage Claude API's vision capabilities in several key ways:

1. **Image Analysis**: Claude analyzes uploaded floor plans to understand:
   - Room dimensions and layout
   - Current furniture placement
   - Window and door positions
   - Lighting conditions

2. **Visual Understanding**: Room photos are analyzed for:
   - Existing furniture and decor
   - Color schemes and materials
   - Lighting quality
   - Space utilization patterns

3. **Contextual Recommendations**: Claude combines visual analysis with user preferences (budget, style, priorities) to generate:
   - Specific furniture recommendations
   - Material suggestions with sustainability ratings
   - Layout optimization advice
   - Budget-friendly alternatives

4. **Natural Language Generation**: Claude formats recommendations in a clear, actionable format with:
   - Structured sections (Room Analysis, Recommendations, Next Steps)
   - Bullet points and formatting
   - Technical explanations made accessible

**Claude API Model Used**: `claude-3-haiku-20240307`

**Note**: The model is automatically selected based on what your API key has access to. If you have access to newer models like `claude-3-5-sonnet-20240620`, you can update the model name in `app.py` for better results.

**Key API Features**:
- Vision/image understanding
- System prompts for sustainability focus
- Extended context (4096 tokens) for detailed responses
- Base64 image encoding for direct image analysis

## 🏗️ Project Structure

```
claudehackathon/
├── app.py                 # Flask backend application
├── templates/
│   └── index.html        # Frontend HTML
├── static/
│   ├── style.css         # Styling
│   └── script.js        # Frontend JavaScript
├── uploads/              # Temporary image storage (auto-created)
├── requirements.txt      # Python dependencies
├── env.example          # Environment variable template
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## 🎯 Challenges & Solutions

### Challenge 1: Image Processing and Base64 Encoding
**Problem**: Need to convert uploaded images to base64 format for Claude API while handling multiple files.

**Solution**: Implemented a robust file handling system using Flask's file uploads, Pillow for image validation, and base64 encoding. Files are temporarily stored, processed, then cleaned up after API calls.

### Challenge 2: Multi-Image Analysis
**Problem**: Claude API needs all images in a single request with proper formatting.

**Solution**: Structured the API call to include floor plan as primary context, then interleave room photos with descriptive text. This allows Claude to understand the full context of the space.

### Challenge 3: Sustainability-Focused Recommendations
**Problem**: Ensuring Claude always prioritizes eco-friendly options regardless of style or budget.

**Solution**: Developed comprehensive system prompts that emphasize sustainability first, with specific guidelines on materials, energy efficiency, and environmental impact. This ensures all recommendations align with our mission.

### Challenge 4: User Experience
**Problem**: API calls can take 30-60 seconds, which can feel slow to users.

**Solution**: Implemented clear loading states, progress indicators, and user feedback. Also added image previews so users can verify their uploads before submission.

## 🚀 Future Plans

### Short-Term Enhancements
- [ ] **Streaming Responses**: Implement response streaming for real-time feedback
- [ ] **Image Annotation**: Allow users to highlight specific areas for detailed analysis
- [ ] **Recommendation Export**: PDF generation for design plans
- [ ] **3D Visualization**: Integration with 3D modeling tools

### Long-Term Vision
- [ ] **Cost Calculator**: Estimate total project costs for recommendations
- [ ] **Sustainability Score**: Quantify environmental impact of design choices
- [ ] **Product Database**: Integration with eco-friendly furniture retailers
- [ ] **Before/After Gallery**: Save and compare multiple design iterations
- [ ] **Community Features**: Share designs and get community feedback
- [ ] **Mobile App**: Native mobile experience for on-the-go design consulting

## 🌍 Impact Potential

- **Accessibility**: Makes professional design advice available to everyone, not just those who can afford designers
- **Sustainability**: Every recommendation reduces carbon footprint and promotes circular economy
- **Education**: Helps users learn about sustainable materials and practices
- **Scalability**: Can serve millions of users without proportional resource consumption
- **Local Economy**: Encourages local sourcing and small business support

## 👥 Team Members & Contributions

- **Your Name** - Full-stack development, Claude API integration, UI/UX design
- [Add team members and their contributions]

## 📝 License

MIT License - Feel free to use this project for your own purposes!

## 🙏 Acknowledgments

- **Anthropic** for providing the Claude API and hackathon resources
- **Claude Builders Club** for organizing this event
- **Sustainabytes, DTI, ENT** for partnership and support
- All mentors and judges for their feedback

## 🔧 Troubleshooting

### "Invalid API Key" Error

If you're getting an "invalid API key" error even though your key is valid, try these steps:

1. **Run the test script**:
   ```bash
   python test_api_key.py
   ```
   This will help diagnose the exact issue.

2. **Check your .env file**:
   - Make sure it's named exactly `.env` (with the dot)
   - Ensure there are no quotes around the API key: `ANTHROPIC_API_KEY=sk-ant-your-key-here` (not `ANTHROPIC_API_KEY="sk-ant-your-key-here"`)
   - Remove any extra spaces before or after the key
   - Make sure the file is in the same directory as `app.py`

3. **Verify API key format**:
   - Anthropic API keys should start with `sk-ant-`
   - Check your key at https://console.anthropic.com
   - Try regenerating a new API key if needed

4. **Check API key status**:
   - Log into https://console.anthropic.com
   - Verify your API key is active and not expired
   - Check if you have sufficient credits/quota

5. **Test via web endpoint**:
   - Start the server: `python app.py`
   - Visit: `http://localhost:5000/api/test`
   - This will show detailed error messages

6. **Environment variable issues**:
   - Make sure you're running the app from the correct directory
   - Try loading the .env file explicitly: `python -c "from dotenv import load_dotenv; load_dotenv(); import os; print(os.getenv('ANTHROPIC_API_KEY'))"`

### Other Common Issues

- **Port already in use**: Use a different port: `python app.py 8080`
- **Image upload fails**: Check file size (max 16MB) and format (PNG, JPG, JPEG, GIF, WEBP)
- **Slow responses**: Image analysis can take 30-60 seconds depending on image size

## 📞 Contact & Questions

For questions or support, please reach out through:
- GitHub Issues
- Email: [your-email]
- Devpost: [your-devpost-profile]

---

**Built with ❤️ for a more sustainable future**

*This project was created for the "Building Tomorrow: AI Solutions for a Resilient World" hackathon on November 15, 2024*

