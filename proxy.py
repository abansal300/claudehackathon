#!/usr/bin/env python3
"""
CORS Proxy Server for Claude API
This server allows your browser to call Claude API without CORS errors

HOW IT WORKS:
1. Browser sends request to this server (localhost:8000/api/claude)
2. This server forwards the request to Claude API with your API key
3. This server sends the response back to your browser

WHY WE NEED THIS:
- Browsers block direct API calls to external services (CORS security)
- This server runs on your computer, so CORS doesn't apply
- The server can safely include your API key in the request

Run with: python proxy.py
Then open: http://localhost:8000/Room.html
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.request
import urllib.parse
import json
import sys

class ProxyHandler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        """Handle CORS preflight requests"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()
    
    def do_POST(self):
        """Proxy POST requests to Claude API"""
        if self.path == '/api/claude':
            try:
                content_length = int(self.headers.get('Content-Length', 0))
                post_data = self.rfile.read(content_length)
                data = json.loads(post_data.decode('utf-8'))
                
                api_key = data.get('apiKey')
                body = data.get('body')
                
                if not api_key:
                    print('❌ No API key provided')
                    self.send_response(400)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(json.dumps({
                        'error': 'API key is required',
                        'message': 'Please provide your Claude API key in the request'
                    }).encode())
                    return

                if not body:
                    print('❌ No request body provided')
                    self.send_response(400)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(json.dumps({
                        'error': 'Request body is required'
                    }).encode())
                    return
                
                print(f'🔑 API Key: {api_key[:15]}...')
                print('📤 Forwarding request to Claude API...')
                
                # Forward request to Anthropic API
                req = urllib.request.Request(
                    'https://api.anthropic.com/v1/messages',
                    data=json.dumps(body).encode('utf-8'),
                    headers={
                        'Content-Type': 'application/json',
                        'x-api-key': api_key,
                        'anthropic-version': '2023-06-01',
                        'anthropic-beta': 'messages-2023-12-15'
                    }
                )
                
                try:
                    with urllib.request.urlopen(req) as response:
                        result = response.read()
                        status = response.getcode()
                        print(f'📥 Claude API response status: {status}')
                        
                        self.send_response(status)
                        self.send_header('Content-Type', 'application/json')
                        self.send_header('Access-Control-Allow-Origin', '*')
                        self.end_headers()
                        self.wfile.write(result)
                except urllib.error.HTTPError as e:
                    error_body = e.read().decode('utf-8')
                    print(f'❌ Claude API error ({e.code}): {error_body[:200]}')
                    self.send_response(e.code)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(error_body.encode())
                except Exception as e:
                    print(f'❌ Network error: {e}')
                    raise
                    
            except json.JSONDecodeError as e:
                print(f'❌ JSON decode error: {e}')
                self.send_response(400)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps({
                    'error': 'Invalid JSON',
                    'message': str(e)
                }).encode())
            except Exception as e:
                print(f'❌ Proxy error: {e}')
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps({
                    'error': 'Proxy server error',
                    'message': str(e)
                }).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_GET(self):
        """Serve static files"""
        path = self.path
        if path == '/' or path == '/Room.html':
            path = '/Room.html'
        
        try:
            file_path = path.lstrip('/')
            with open(file_path, 'rb') as f:
                content = f.read()
                self.send_response(200)
                
                # Set content type
                if path.endswith('.html'):
                    self.send_header('Content-Type', 'text/html')
                elif path.endswith('.js'):
                    self.send_header('Content-Type', 'application/javascript')
                elif path.endswith('.css'):
                    self.send_header('Content-Type', 'text/css')
                else:
                    self.send_header('Content-Type', 'application/octet-stream')
                
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(content)
        except FileNotFoundError:
            self.send_response(404)
            self.send_header('Content-Type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'File not found')
        except Exception as e:
            print(f'❌ Error serving file: {e}')
            self.send_response(500)
            self.end_headers()
    
    def log_message(self, format, *args):
        """Suppress default request logging"""
        pass

if __name__ == '__main__':
    PORT = 8000
    
    print('\n' + '=' * 50)
    print('🚀 Python CORS Proxy Server')
    print('=' * 50)
    print(f'📍 Server running at: http://localhost:{PORT}')
    print(f'📁 Serving files from: {sys.path[0]}')
    print(f'\n📖 Open your app at: http://localhost:{PORT}/Room.html')
    print('\n💡 How it works:')
    print('   1. Your browser sends requests to this server')
    print('   2. This server forwards them to Claude API')
    print('   3. Responses come back through this server')
    print('\n⏹️  Press Ctrl+C to stop the server\n')
    
    try:
        server = HTTPServer(('localhost', PORT), ProxyHandler)
        server.serve_forever()
    except KeyboardInterrupt:
        print('\n👋 Server stopped')
        server.shutdown()
    except OSError as e:
        if e.errno == 48 or 'Address already in use' in str(e):
            print(f'\n❌ Port {PORT} is already in use!')
            print('   Another server might be running.')
            print('   Try:')
            print('   - Close the other server')
            print('   - Or change PORT in proxy.py to a different number')
        else:
            print(f'\n❌ Error starting server: {e}')
        sys.exit(1)
