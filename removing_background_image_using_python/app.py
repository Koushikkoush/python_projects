from rembg import remove
from PIL import Image

input_path = 'masai.jpg'
output_path = 'masai_with_bg.png'

inp = Image.open(input_path)
output = remove(inp)

background = Image.new("RGB", output.size, (255, 255, 255))
background.paste(output, (0, 0), output)

background.save(output_path)

print(f"File saved to {output_path}")