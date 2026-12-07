"""Build the seven-page LinkedIn document from the rendered portrait PNGs."""
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parent
paths=sorted((root/'examples'/'carousel').glob('*.png'))
if len(paths)!=7:
    raise ValueError('Expected seven carousel pages. Run render.py --png first.')
pages=[Image.open(path).convert('RGB') for path in paths]
pages[0].save(root/'OneDirectory-Carousel.pdf',save_all=True,append_images=pages[1:],resolution=144,quality=95,title='Three ways to find someone in Microsoft 365',author='OneDirectory')
