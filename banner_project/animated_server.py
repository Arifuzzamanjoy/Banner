#!/usr/bin/env python3
"""
Simple web server to showcase the cosmic banners with animation
"""

import http.server
import socketserver
import os
import webbrowser
from threading import Timer

PORT = 8080

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory="/root/scap/Banner/banner_project", **kwargs)
    
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

def open_browser():
    webbrowser.open(f'http://localhost:{PORT}/animated_cosmic_banner.html')

def main():
    os.chdir("/root/scap/Banner/banner_project")
    
    with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
        print(f"🚀 Cosmic Banner Server starting...")
        print(f"📡 Server running at: http://localhost:{PORT}")
        print(f"🌟 Gallery page: http://localhost:{PORT}/gallery.html")
        print(f"🎬 ANIMATED Banner (HTML): http://localhost:{PORT}/animated_cosmic_banner.html")
        print(f"🎥 ANIMATED Banner (GIF): http://localhost:{PORT}/animated_cosmic_banner.gif")
        print(f"⚡ Optimized GIF: http://localhost:{PORT}/animated_cosmic_banner_optimized.gif")
        print(f"✨ Generated Banner: http://localhost:{PORT}/cosmic_banner_with_generated_logos.png")
        print(f"🎨 Banner Showcase: http://localhost:{PORT}/banner_showcase.png")
        print(f"🏢 Logo Collection: http://localhost:{PORT}/generated_logos/")
        print(f"📐 Embeddable Banner: http://localhost:{PORT}/prwire_banner_embed.html")
        print(f"\n🔥 Press Ctrl+C to stop the server")
        
        # Open browser after a short delay
        Timer(1.0, open_browser).start()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Server stopped.")

if __name__ == "__main__":
    main()
