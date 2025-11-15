"""
Module for creating 3D environments from floor plans and products.
Generates customized Room.html files with pre-loaded data.
"""

import os
import json
import uuid
import re
from typing import List, Dict, Any


def parse_products_from_recommendations(recommendations_text: str) -> List[Dict[str, Any]]:
    """
    Parse products from Claude's recommendations text.
    Looks for a "Products & Items List" section and extracts structured product data.
    """
    products = []
    lines = recommendations_text.split('\n')
    in_product_section = False
    section_variations = [
        'Products & Items List',
        'Products and Items List',
        'Products & Items',
        'Products and Items',
        'Recommended Products',
        'Product List',
        'Items List',
        'Products:',
        'Items:'
    ]
    
    for i, line in enumerate(lines):
        # Detect start of products section (check current and next few lines)
        line_lower = line.lower()
        if not in_product_section:
            for variation in section_variations:
                if variation.lower() in line_lower:
                    in_product_section = True
                    # Also check if next line says something like "For each item" or has examples
                    break
            if in_product_section:
                continue
        
        # Stop at next major section (numbered sections 4-9, headers, etc.)
        if in_product_section:
            line_stripped = line.strip()
            if (line_stripped.startswith(('4.', '5.', '6.', '7.', '8.', '9.', '##', '**')) and 
                any(word in line_lower for word in ['layout', 'budget', 'actionable', 'next steps', 'optimization', 'conscious'])):
                # But only break if it's clearly a new major section, not a sub-item
                if not any(cat in line_lower for cat in ['furniture', 'lighting', 'plant', 'decor', 'item', 'product']):
                    break
        
        if in_product_section:
            line = line.strip()
            # Skip empty lines, headers, and example explanations
            if not line or line.startswith('#') or 'example' in line_lower[:20]:
                continue
            
            # Parse product lines (format: [Category] Name - dimensions - material - placement - color)
            # Match lines starting with -, *, •, or numbered sub-items
            if re.match(r'^[-*•]\s*\[', line) or re.match(r'^\d+[.)]\s*\[', line) or (line.startswith('[') and ']' in line):
                # Remove bullet, number, or other prefix
                clean_line = re.sub(r'^[-*•]\s*', '', line)
                clean_line = re.sub(r'^\d+[.)]\s*', '', clean_line)
                
                if '[' in clean_line and ']' in clean_line:
                    try:
                        category_end = clean_line.index(']')
                        category = clean_line[1:category_end].strip()
                        rest = clean_line[category_end + 1:].strip()
                        
                        # Split by " - " (space-dash-space) which is the standard separator
                        # This handles most cases correctly
                        parts = [p.strip() for p in rest.split(' - ') if p.strip()]
                        
                        # If that didn't work, try splitting by just "-" but skip if it's in quotes
                        if len(parts) < 2 and '-' in rest:
                            parts = []
                            in_quotes = False
                            current = []
                            for char in rest:
                                if char == '"':
                                    in_quotes = not in_quotes
                                    current.append(char)
                                elif char == '-' and not in_quotes and (not current or current[-1] == ' '):
                                    if current:
                                        parts.append(''.join(current).strip())
                                    current = []
                                else:
                                    current.append(char)
                            if current:
                                parts.append(''.join(current).strip())
                        
                        # Extract components
                        name = parts[0].strip() if len(parts) > 0 else rest.strip()
                        dimensions = parts[1].strip() if len(parts) > 1 else ''
                        material = parts[2].strip() if len(parts) > 2 else ''
                        placement = parts[3].strip() if len(parts) > 3 else ''
                        color_style = parts[4].strip() if len(parts) > 4 else ''
                        
                        # Clean up name (remove quotes)
                        name = name.strip('"\' ')

                        if name and len(name) > 2:  # Only add if we have a valid name
                            products.append({
                                'category': category,
                                'name': name,
                                'dimensions': dimensions,
                                'material': material,
                                'placement': placement,
                                'color_style': color_style,
                                'type': category.lower()  # Add type for compatibility
                            })
                    except (ValueError, IndexError) as e:
                        # Try simpler parsing as fallback
                        if '[' in line and ']' in line:
                            try:
                                match = re.search(r'\[([^\]]+)\]\s*(.+?)(?:\s*-\s*|$)', line)
                                if match:
                                    products.append({
                                        'category': match.group(1),
                                        'name': match.group(2).strip().split(' - ')[0],
                                        'dimensions': '',
                                        'material': '',
                                        'placement': '',
                                        'color_style': '',
                                        'type': match.group(1).lower()
                                    })
                            except:
                                pass
                        continue
    
    # If no products found with bracket format, try to extract from any list items
    if len(products) == 0:
        print("Warning: No products found with standard format, trying alternative parsing...")
        for line in lines:
            if re.search(r'(sofa|chair|table|lamp|plant|decor|furniture|lighting)', line.lower()):
                # Try to extract any furniture mentions
                match = re.search(r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:coffee table|sofa|chair|lamp|plant|art)', line, re.IGNORECASE)
                if match:
                    products.append({
                        'category': 'Furniture',
                        'name': match.group(0),
                        'dimensions': '',
                        'material': '',
                        'placement': '',
                        'color_style': '',
                        'type': 'furniture'
                    })
    
    return products


def create_3d_room(floor_plan_path: str, products: List[Dict[str, Any]], 
                   style: str = 'modern', base_room_html: str = 'Room.html') -> Dict[str, Any]:
    """
    Create a customized 3D environment by generating a Room.html file with
    pre-loaded floor plan and products.
    
    Args:
        floor_plan_path: Path to the uploaded floor plan image
        products: List of product dictionaries from Claude recommendations
        style: Style preference (for future use)
        base_room_html: Path to the base Room.html template
        
    Returns:
        Dictionary with environment_id and url to the generated HTML file
    """
    environment_id = str(uuid.uuid4())
    output_dir = os.path.join('static', '3d-environments')
    os.makedirs(output_dir, exist_ok=True)
    output_html_path = os.path.join(output_dir, f'{environment_id}.html')
    output_json_path = os.path.join(output_dir, f'{environment_id}.json')
    
    # Read the base Room.html template
    if not os.path.exists(base_room_html):
        raise FileNotFoundError(f"Base Room.html template not found: {base_room_html}")
    
    with open(base_room_html, 'r', encoding='utf-8') as f:
        room_html_content = f.read()
    
    # Create floor plan URL (accessible via Flask route)
    floor_plan_filename = os.path.basename(floor_plan_path)
    # Use Flask route /static/uploads/<filename> which maps to uploads/ folder
    floor_plan_url = f'/static/uploads/{floor_plan_filename}'
    
    # Inject initialization script into the HTML
    # Directly assign JSON object (much safer than string parsing)
    print(f"🔧 Creating 3D environment with {len(products)} products")
    for i, p in enumerate(products, 1):
        print(f"   Product {i}: [{p.get('category', '?')}] {p.get('name', '?')}")
    
    initialization_script = f'''    <!-- Auto-initialization data -->
    <script>
        // Initialize with floor plan and products - runs immediately
        (function() {{
            window.INITIAL_FLOOR_PLAN_URL = {json.dumps(floor_plan_url)};
            window.INITIAL_PRODUCTS_JSON = {json.dumps(products)};
            console.log('✅ Initialization data loaded');
            console.log('✅ Floor plan URL:', window.INITIAL_FLOOR_PLAN_URL);
            console.log('✅ Products data loaded:', window.INITIAL_PRODUCTS_JSON);
            console.log('✅ Number of products:', window.INITIAL_PRODUCTS_JSON ? window.INITIAL_PRODUCTS_JSON.length : 0);
        }})();
    </script>
    '''
    
    # Try to insert before the main script tag (after <body>)
    if '</head>' in room_html_content:
        room_html_content = room_html_content.replace('</head>', f'{initialization_script}\n</head>')
    elif '<body>' in room_html_content:
        # Insert right after <body> tag
        room_html_content = room_html_content.replace('<body>', f'<body>\n{initialization_script}')
    else:
        # Insert before first <script>
        script_pos = room_html_content.find('<script>')
        if script_pos >= 0:
            room_html_content = room_html_content[:script_pos] + initialization_script + '\n    ' + room_html_content[script_pos:]
    
    # Write the customized HTML file
    with open(output_html_path, 'w', encoding='utf-8') as f:
        f.write(room_html_content)
    
    # Save environment metadata
    environment_data = {
        'id': environment_id,
        'floor_plan_path': floor_plan_path,
        'floor_plan_url': floor_plan_url,
        'products': products,
        'style': style,
        'timestamp': os.path.getmtime(floor_plan_path) if os.path.exists(floor_plan_path) else None
    }
    with open(output_json_path, 'w', encoding='utf-8') as f:
        json.dump(environment_data, f, indent=2)
    
    return {
        'id': environment_id,
        'url': f'/static/3d-environments/{environment_id}.html'
    }


def load_environment_data(environment_id: str) -> Dict[str, Any]:
    """Load environment metadata from JSON file."""
    file_path = os.path.join('static', '3d-environments', f'{environment_id}.json')
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"3D environment data for ID {environment_id} not found.")
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

