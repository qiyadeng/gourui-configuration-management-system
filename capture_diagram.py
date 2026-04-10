from playwright.sync_api import sync_playwright
import os

html_file_path = os.path.abspath('architecture_diagram.html')
file_url = f'file://{html_file_path}'
output_path = os.path.abspath('architecture_preview.png')

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    # Set viewport to 16:9 1280x720 + margins
    page = browser.new_page(viewport={'width': 1400, 'height': 800})
    
    print(f"Loading {file_url}...")
    page.goto(file_url)
    page.wait_for_load_state('networkidle')
    
    # Capture the .canvas element specifically
    canvas = page.locator('.canvas')
    canvas.screenshot(path=output_path)
    
    browser.close()

print(f"Screenshot saved to {output_path}")
