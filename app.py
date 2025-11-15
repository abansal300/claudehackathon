import os
import base64
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from anthropic import Anthropic
from werkzeug.utils import secure_filename
from PIL import Image
import io

load_dotenv()

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# Ensure static directory exists for 3D environments
os.makedirs(os.path.join('static', '3d-environments'), exist_ok=True)

# Ensure uploads directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize Claude client
api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    raise ValueError("ANTHROPIC_API_KEY not found in environment variables. Please set it in .env file.")

# Strip whitespace from API key (common issue)
api_key = api_key.strip()

# Validate API key format
if not api_key.startswith('sk-ant-'):
    raise ValueError("API key format appears incorrect. Anthropic API keys should start with 'sk-ant-'. Please check your .env file.")

client = Anthropic(api_key=api_key)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


def encode_image_to_base64(image_path):
    """Convert image file to base64 encoded string for Claude API."""
    with open(image_path, 'rb') as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')


def get_image_media_type(filename):
    """Get MIME type based on file extension."""
    ext = filename.rsplit('.', 1)[1].lower()
    mime_types = {
        'png': 'image/png',
        'jpg': 'image/jpeg',
        'jpeg': 'image/jpeg',
        'gif': 'image/gif',
        'webp': 'image/webp'
    }
    return mime_types.get(ext, 'image/jpeg')


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/test', methods=['GET'])
def test_api_key():
    """Test endpoint to verify API key is working."""
    try:
        # Simple test call to verify API key
        response = client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=50,
            messages=[
                {
                    "role": "user",
                    "content": "Say 'API key is working' if you receive this message."
                }
            ]
        )
        return jsonify({
            'success': True,
            'message': 'API key is valid!',
            'response': response.content[0].text
        })
    except Exception as e:
        error_msg = str(e)
        return jsonify({
            'success': False,
            'error': error_msg,
            'details': 'Please check your ANTHROPIC_API_KEY in the .env file. Make sure it starts with "sk-ant-" and has no extra whitespace.'
        }), 401


@app.route('/api/analyze', methods=['POST'])
def analyze_room():
    """Analyze uploaded images and provide sustainable design recommendations."""
    try:
        if 'floor_plan' not in request.files or 'room_photos' not in request.files:
            return jsonify({'error': 'Missing required files'}), 400
        
        floor_plan = request.files['floor_plan']
        room_photos = request.files.getlist('room_photos')
        budget = request.form.get('budget', 'medium')
        style = request.form.get('style', 'modern')
        priorities = request.form.get('priorities', 'sustainability,functionality,aesthetics')
        
        if floor_plan.filename == '':
            return jsonify({'error': 'No floor plan selected'}), 400
        
        if not room_photos or all(photo.filename == '' for photo in room_photos):
            return jsonify({'error': 'No room photos selected'}), 400
        
        # Process floor plan
        if not allowed_file(floor_plan.filename):
            return jsonify({'error': 'Invalid floor plan file type'}), 400
        
        floor_plan_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(floor_plan.filename))
        floor_plan.save(floor_plan_path)
        floor_plan_base64 = encode_image_to_base64(floor_plan_path)
        floor_plan_type = get_image_media_type(floor_plan.filename)
        
        # Process room photos (up to 5)
        room_photo_data = []
        for i, photo in enumerate(room_photos[:5]):
            if photo.filename == '':
                continue
            if not allowed_file(photo.filename):
                continue
            
            photo_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(f"{i}_{photo.filename}"))
            photo.save(photo_path)
            photo_base64 = encode_image_to_base64(photo_path)
            photo_type = get_image_media_type(photo.filename)
            room_photo_data.append({
                'type': 'image',  # Must be 'image', not the MIME type
                'source': {
                    'type': 'base64',
                    'media_type': photo_type,  # MIME type goes here
                    'data': photo_base64
                }
            })
        
        if not room_photo_data:
            return jsonify({'error': 'No valid room photos uploaded'}), 400
        
        # Build message content for Claude API
        message_content = [
            {
                'type': 'image',
                'source': {
                    'type': 'base64',
                    'media_type': floor_plan_type,
                    'data': floor_plan_base64
                }
            },
            {
                'type': 'text',
                'text': f"This is a floor plan of the space. I'll provide room photos next."
            }
        ]
        
        # Add room photos
        for i, photo_data in enumerate(room_photo_data):
            message_content.append(photo_data)
            message_content.append({
                'type': 'text',
                'text': f"Room photo {i+1}"
            })
        
        # Add analysis request
        message_content.append({
            'type': 'text',
            'text': f"""
Please analyze these images (floor plan and room photos) and provide sustainable interior design recommendations.

Context:
- Budget: {budget}
- Preferred Style: {style}
- Priorities: {priorities}

Please provide:
1. **Room Analysis**: Describe what you see in the floor plan and room photos (layout, current furniture, lighting, space usage)

2. **Sustainable Design Recommendations**:
   - Eco-friendly furniture suggestions (reclaimed wood, bamboo, recycled materials)
   - Sustainable flooring and wall treatment options
   - Energy-efficient lighting solutions (LED, natural light optimization)
   - Low-VOC paint and material recommendations
   - Plants for air quality and aesthetics
   - Water-saving fixtures if applicable

3. **Products & Items List** (CRITICAL - Required for 3D Environment):
   This is the MOST IMPORTANT section. You MUST provide a detailed, structured list of ALL recommended furniture and items that will be placed in the 3D room. For EACH item, use this EXACT format:
   
   - [Category] Item Name - Dimensions (e.g., "48\" x 24\" x 18\"") - Material Description - Placement Location (e.g., "center of room", "left corner", "near window") - Color/Style
   
   Examples:
   - [Furniture] Bamboo Coffee Table - 48\" x 24\" x 18\" - Reclaimed bamboo with natural finish - Center of living room near sofa - Medium brown with natural grain
   - [Lighting] LED Floor Lamp - 60\" height x 8\" base - Recycled aluminum with adjustable shade - Left corner near reading chair - Natural wood base with white shade
   - [Plants] Snake Plant - 24\" height - Recycled ceramic pot - Near window for natural light - Green leaves with vertical growth pattern
   - [Furniture] Recycled Fabric Sofa - 84\" x 36\" x 34\" - Sustainable fabric with recycled foam - Against main wall facing center - Gray eco-friendly fabric
   - [Decor] Wall Art Set - 24\" x 36\" - Recycled frame with sustainable print - Above sofa on main wall - Natural earth tones
   
   IMPORTANT: 
   - Include at least 5-8 specific furniture items and decor pieces
   - Use categories like: Furniture, Lighting, Plants, Decor, Textiles, Accessories
   - Provide approximate dimensions (width x depth x height)
   - Include placement suggestions (where in the room)
   - Mention colors/materials for visual accuracy
   - Focus on sustainable, eco-friendly items

4. **Layout Optimization**: 
   - How to improve space utilization
   - Furniture placement for better flow and energy efficiency
   - Suggestions for multi-functional pieces

5. **Budget-Conscious Sustainable Options**: 
   - Cost-effective eco-friendly alternatives
   - DIY sustainable design ideas
   - Where to find second-hand or upcycled furniture

6. **Actionable Next Steps**: 
   - Priority recommendations to implement first
   - Estimated impact (energy savings, carbon footprint reduction)

Please be specific, practical, and focus on sustainability throughout your recommendations. Format your response clearly with sections and bullet points. MOST IMPORTANTLY: Make sure the "Products & Items List" section includes detailed items in the format specified above, as these will be automatically placed in a 3D visualization.
"""
        })
        
        # Call Claude API
        system_prompt = """You are an expert sustainable interior designer who specializes in eco-friendly home design. 
Your recommendations should prioritize:
- Environmental sustainability (recycled materials, renewable resources, low carbon footprint)
- Energy efficiency
- Indoor air quality
- Long-term durability and repairability
- Local sourcing when possible
- Minimal waste and packaging

Provide practical, actionable advice that balances sustainability with aesthetics and functionality."""
        
        try:
            response = client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=4096,
                system=system_prompt,
                messages=[
                    {
                        "role": "user",
                        "content": message_content
                    }
                ]
            )
            
            recommendations = response.content[0].text
            
            # Debug: Log recommendations length
            print(f"📝 Received recommendations ({len(recommendations)} characters)")
        except Exception as api_error:
            # Provide more detailed error messages for common Anthropic API errors
            error_msg = str(api_error)
            
            if "authentication_error" in error_msg.lower() or "invalid api key" in error_msg.lower():
                return jsonify({
                    'error': f'API Authentication Error: {error_msg}. Please verify your ANTHROPIC_API_KEY in the .env file is correct and active.'
                }), 401
            elif "rate_limit" in error_msg.lower():
                return jsonify({
                    'error': f'Rate Limit Error: {error_msg}. Please wait a moment and try again.'
                }), 429
            elif "invalid_request_error" in error_msg.lower():
                return jsonify({
                    'error': f'Invalid Request: {error_msg}. Please check your image files and try again.'
                }), 400
            else:
                # Generic error with full message for debugging
                return jsonify({
                    'error': f'Claude API Error: {error_msg}'
                }), 500
        
        # Parse products from recommendations
        from three_d_module import parse_products_from_recommendations
        products = parse_products_from_recommendations(recommendations)
        
        # Debug: Log parsed products
        print(f"📦 Parsed {len(products)} products from recommendations:")
        for i, p in enumerate(products, 1):
            print(f"   {i}. [{p.get('category', '?')}] {p.get('name', '?')} - {p.get('dimensions', 'no dims')}")
        
        # Clean up uploaded room photos (keep floor plan for 3D environment)
        try:
            for i in range(len(room_photo_data)):
                photo_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(f"{i}_{room_photos[i].filename}"))
                if os.path.exists(photo_path):
                    os.remove(photo_path)
        except:
            pass  # Don't fail if cleanup fails
        
        # Return recommendations and metadata for 3D environment creation
        return jsonify({
            'success': True,
            'recommendations': recommendations,
            'floor_plan_path': floor_plan_path,  # Keep for 3D environment
            'floor_plan_filename': floor_plan.filename,
            'products': products,  # Parsed product list
            'style': style,
            'budget': budget
        })
    
    except Exception as e:
        # Log full error for debugging (in production, use proper logging)
        import traceback
        error_details = traceback.format_exc()
        print(f"Error details: {error_details}")  # Debug output
        return jsonify({'error': f'Error processing request: {str(e)}'}), 500


@app.route('/api/create-3d-environment', methods=['POST'])
def create_3d_environment():
    """Create a 3D environment from floor plan and products."""
    try:
        data = request.get_json()
        floor_plan_path = data.get('floor_plan_path')
        products = data.get('products', [])
        style = data.get('style', 'modern')
        
        if not floor_plan_path:
            return jsonify({'error': 'Floor plan path is required'}), 400
        
        # Validate floor plan file exists
        if not os.path.exists(floor_plan_path):
            return jsonify({'error': 'Floor plan file not found'}), 404
        
        from three_d_module import create_3d_room
        
        # Create 3D environment
        result = create_3d_room(
            floor_plan_path=floor_plan_path,
            products=products,
            style=style,
            base_room_html='Room.html'
        )
        
        return jsonify({
            'success': True,
            'environment_id': result['id'],
            'environment_url': result['url']
        })
        
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Error creating 3D environment: {error_details}")
        return jsonify({'error': f'Error creating 3D environment: {str(e)}'}), 500


@app.route('/api/3d-environment/<environment_id>', methods=['GET'])
def get_3d_environment(environment_id):
    """Get 3D environment metadata."""
    try:
        from three_d_module import load_environment_data
        environment_data = load_environment_data(environment_id)
        return jsonify({
            'success': True,
            'environment': environment_data
        })
    except FileNotFoundError:
        return jsonify({'error': 'Environment not found'}), 404
    except Exception as e:
        return jsonify({'error': f'Error loading environment: {str(e)}'}), 500


@app.route('/static/uploads/<filename>')
def serve_upload(filename):
    """Serve uploaded files from the uploads directory."""
    from flask import send_from_directory
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


if __name__ == '__main__':
    import sys
    # Check for PORT environment variable first (common in deployment)
    port = int(os.getenv('PORT', 5000))
    # Check command line argument for port
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"Invalid port number: {sys.argv[1]}. Using default port 5000.")
            port = 5000
    app.run(debug=True, host='0.0.0.0', port=port)

