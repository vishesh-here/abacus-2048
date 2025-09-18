#!/usr/bin/env python3
"""
Script to rebrand 2048 game with Abacus AI colors and branding
"""

import re

# Abacus AI color palette (extracted from their website)
ABACUS_COLORS = {
    # Original -> Abacus AI replacement
    '#faf8ef': '#07080f',  # Background: light beige -> dark blue-black
    '#776e65': '#ffffff',  # Text color: brown -> white
    '#bbada0': '#0a0f19',  # Game container: beige -> dark blue
    '#eee4da': '#2e5bff',  # Empty tile: light beige -> Abacus blue
    '#ede0c8': '#0063fa',  # Tile 2: beige -> primary blue
    '#f2b179': '#38bfa1',  # Tile 4: orange -> teal
    '#f59563': '#71f4c8',  # Tile 8: orange -> light teal
    '#f67c5f': '#5c1cb2',  # Tile 16: red-orange -> purple
    '#f65e3b': '#2e5bff',  # Tile 32: red -> secondary blue
    '#edcc61': '#38bfa1',  # Tile 64: yellow -> teal
    '#edcf72': '#71f4c8',  # Tile 128: yellow -> light teal
    '#edc22e': '#0063fa',  # Tile 256: yellow -> primary blue
    '#edc53f': '#2e5bff',  # Tile 512: yellow -> secondary blue
    '#edc850': '#5c1cb2',  # Tile 1024: yellow -> purple
    '#f9f6f2': '#ffffff',  # Light text: cream -> white
    '#8f7a66': '#0d101b',  # Button background: brown -> dark blue
    '#d8d4d0': '#0d111d',  # Border: light gray -> dark blue
    '#3c3a32': '#000000',  # Dark text: dark brown -> black
}

def update_css_colors(css_content):
    """Replace original colors with Abacus AI colors in CSS content"""
    updated_content = css_content
    
    for original_color, new_color in ABACUS_COLORS.items():
        # Case-insensitive replacement
        pattern = re.compile(re.escape(original_color), re.IGNORECASE)
        updated_content = pattern.sub(new_color, updated_content)
    
    return updated_content

def update_html_title(html_content):
    """Update the title in HTML content"""
    # Update page title
    html_content = re.sub(r'<title>.*?</title>', '<title>2048 - Abacus AI Edition</title>', html_content)
    
    # Update h1 title
    html_content = re.sub(r'<h1 class="title">.*?</h1>', '<h1 class="title">2048</h1>', html_content)
    
    # Update game intro to mention Abacus AI Edition
    html_content = re.sub(
        r'<p class="game-intro">Join the numbers and get to the <strong>2048 tile!</strong></p>',
        '<p class="game-intro">Join the numbers and get to the <strong>2048 tile!</strong> - Abacus AI Edition</p>',
        html_content
    )
    
    return html_content

def main():
    # Update CSS file
    print("Updating CSS colors...")
    with open('style/main.css', 'r') as f:
        css_content = f.read()
    
    updated_css = update_css_colors(css_content)
    
    with open('style/main.css', 'w') as f:
        f.write(updated_css)
    
    print("CSS colors updated successfully!")
    
    # Update HTML file
    print("Updating HTML title...")
    with open('index.html', 'r') as f:
        html_content = f.read()
    
    updated_html = update_html_title(html_content)
    
    with open('index.html', 'w') as f:
        f.write(updated_html)
    
    print("HTML title updated successfully!")
    print("Rebranding complete!")

if __name__ == "__main__":
    main()
