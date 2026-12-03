import argparse
from pathlib import Path
from PIL import Image, ImageEnhance

def upscale(img: Image.Image, scale: int = 4, sharpen: float = 1.0) -> Image.Image:
    w, h = img.size
    out = img.resize((w * scale, h * scale), Image.Resampling.LANCZOS)
    if sharpen != 1.0:
        out = ImageEnhance.Sharpness(out).enhance(sharpen)
    return out

def process_file(src: Path, dst_dir: Path, scale: int, sharpen: float) -> Path:
    with Image.open(src) as img:
        img = img.convert('RGBA')
        out = upscale(img, scale=scale, sharpen=sharpen)
        dst_dir.mkdir(parents=True, exist_ok=True)
        dst = dst_dir / f'{src.stem}_{scale}x{src.suffix.lower()}'
        if dst.suffix.lower() in ('.jpg', '.jpeg'):
            out = out.convert('RGB')
        out.save(dst)
        return dst

def main():
    p = argparse.ArgumentParser(description='Offline AI-style image upscaler demo')
    p.add_argument('input', type=Path, help='Input image or folder')
    p.add_argument('-o', '--output', type=Path, default=Path('upscaled'))
    p.add_argument('-s', '--scale', type=int, default=4, choices=(2, 4))
    p.add_argument('--sharpen', type=float, default=1.15)
    args = p.parse_args()
    exts = {'.png', '.jpg', '.jpeg', '.webp', '.bmp'}
    if args.input.is_dir():
        files = [f for f in args.input.iterdir() if f.suffix.lower() in exts]
    else:
        files = [args.input]
    for f in files:
        out = process_file(f, args.output, args.scale, args.sharpen)
        print(f'Upscaled: {f} -> {out}')

if __name__ == '__main__':
    main()