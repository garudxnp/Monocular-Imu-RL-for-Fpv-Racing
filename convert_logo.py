import base64
import os

png_path = r'C:/Users/adars/.gemini/antigravity/brain/b1e14bd1-5ded-4787-9816-97c9b195a124/uploaded_image_1767828174879.png'
logo_variants = [
    r'c:/Users/adars/Desktop/gcx/qgroundcontrol/resources/QGCLogoFull.svg',
    r'c:/Users/adars/Desktop/gcx/qgroundcontrol/resources/QGCLogoWhite.svg',
    r'c:/Users/adars/Desktop/gcx/qgroundcontrol/resources/QGCLogoBlack.svg',
    r'c:/Users/adars/Desktop/gcx/qgroundcontrol/resources/QGCLogoArrow.svg'
]

with open(png_path, "rb") as image_file:
    encoded_string = base64.b64encode(image_file.read()).decode('utf-8')

svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" width="72" height="72" viewBox="0 0 72 72">
  <image href="data:image/png;base64,{encoded_string}" x="0" y="0" width="72" height="72"/>
</svg>'''

for svg_out_path in logo_variants:
    with open(svg_out_path, "w") as f:
        f.write(svg_content)
    print(f"Successfully created {svg_out_path}")
