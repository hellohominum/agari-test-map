#!/usr/bin/env python3
"""
Simple HTTP server with CORS support for MapLibre local development.
This ensures all GeoJSON and style files are served with proper headers.
"""

import http.server
import socketserver
import sys

PORT = 8080

class CORSRequestHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP request handler with CORS headers."""
    
    def end_headers(self):
        """Add CORS headers to all responses."""
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()
    
    def do_OPTIONS(self):
        """Handle preflight requests."""
        self.send_response(200)
        self.end_headers()
    
    def guess_type(self, path):
        """Ensure GeoJSON files have correct MIME type."""
        mimetype = super().guess_type(path)
        if path.endswith('.geojson'):
            return 'application/geo+json'
        elif path.endswith('.json'):
            return 'application/json'
        return mimetype

def main():
    """Start the HTTP server."""
    try:
        with socketserver.TCPServer(("", PORT), CORSRequestHandler) as httpd:
            print(f"✓ Server running at http://localhost:{PORT}")
            print(f"✓ Open http://localhost:{PORT} in your browser")
            print("✓ Press Ctrl+C to stop the server\n")
            httpd.serve_forever()
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"✗ Error: Port {PORT} is already in use.")
            print(f"  Try stopping other servers or use a different port.")
            sys.exit(1)
        else:
            raise
    except KeyboardInterrupt:
        print("\n\n✓ Server stopped.")
        sys.exit(0)

if __name__ == "__main__":
    main()
