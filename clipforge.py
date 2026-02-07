#!/usr/bin/env python3
"""ClipForge - AI Clip Art Bundle Generator for Etsy"""

import json
import os
import random
import string
import zipfile
from pathlib import Path
from textwrap import dedent

import click

NICHES_FILE = Path(__file__).parent / "niches.json"
OUTPUT_DIR = Path(__file__).parent / "output"
BUNDLES_DIR = Path(__file__).parent / "bundles"


def load_niches():
    with open(NICHES_FILE) as f:
        return json.load(f)["niches"]


def get_niche(niche_id):
    for n in load_niches():
        if n["id"] == niche_id:
            return n
    raise click.ClickException(f"Unknown niche: {niche_id}. Use 'list' to see available niches.")


def generate_demo_image(width=1024, height=1024, label="clip art"):
    """Generate a placeholder PNG with Pillow."""
    from PIL import Image, ImageDraw, ImageFont

    colors = [
        (255, 182, 193), (173, 216, 230), (144, 238, 144),
        (255, 218, 185), (221, 160, 221), (255, 255, 224),
        (176, 224, 230), (255, 228, 225), (240, 230, 140),
        (216, 191, 216),
    ]
    bg = random.choice(colors)
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Draw a soft shape
    margin = 80
    shape_type = random.choice(["ellipse", "rounded_rect"])
    if shape_type == "ellipse":
        draw.ellipse([margin, margin, width - margin, height - margin], fill=bg + (220,))
    else:
        draw.rounded_rectangle(
            [margin, margin, width - margin, height - margin],
            radius=60, fill=bg + (220,)
        )

    # Add label text
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 36)
    except (OSError, IOError):
        font = ImageFont.load_default()

    text = label[:30]
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(
        ((width - tw) // 2, (height - th) // 2),
        text, fill=(80, 80, 80, 200), font=font
    )

    # Add "DEMO" watermark
    try:
        wm_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 20)
    except (OSError, IOError):
        wm_font = ImageFont.load_default()
    draw.text((width - 100, height - 40), "DEMO", fill=(150, 150, 150, 150), font=wm_font)

    return img


def generate_with_openai(prompt, size="1024x1024"):
    """Generate image using DALL-E 3."""
    from openai import OpenAI
    import requests
    from io import BytesIO
    from PIL import Image

    client = OpenAI()
    response = client.images.generate(
        model="dall-e-3",
        prompt=prompt,
        size=size,
        quality="standard",
        n=1,
    )
    image_url = response.data[0].url
    img_response = requests.get(image_url)
    return Image.open(BytesIO(img_response.content)).convert("RGBA")


def remove_background(img):
    """Remove background using rembg."""
    from rembg import remove
    from io import BytesIO
    from PIL import Image

    buf = BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    result = remove(buf.read())
    return Image.open(BytesIO(result)).convert("RGBA")


@click.group()
def cli():
    """ClipForge - AI Clip Art Bundle Generator for Etsy"""
    pass


@cli.command()
def list():
    """List available niches."""
    niches = load_niches()
    click.echo(f"\n{'ID':<25} {'Name':<25} {'Bundle Size':<12} {'Price Range'}")
    click.echo("-" * 75)
    for n in niches:
        click.echo(f"{n['id']:<25} {n['name']:<25} {n['bundle_size']:<12} {n['price_range']}")


@cli.command()
@click.option("--niche", required=True, help="Niche ID to generate for")
@click.option("--count", default=10, help="Number of images to generate")
@click.option("--demo", is_flag=True, help="Use demo/placeholder images instead of AI")
@click.option("--remove-bg", is_flag=True, help="Remove backgrounds (requires rembg)")
def generate(niche, count, demo, remove_bg):
    """Generate clip art images for a niche."""
    niche_data = get_niche(niche)
    out_dir = OUTPUT_DIR / niche
    out_dir.mkdir(parents=True, exist_ok=True)

    click.echo(f"Generating {count} images for '{niche_data['name']}'...")

    for i in range(count):
        variant = niche_data["variants"][i % len(niche_data["variants"])]
        prompt_template = niche_data["prompts"][i % len(niche_data["prompts"])]
        prompt = prompt_template.replace("{flower}", variant).replace(
            "{animal}", variant
        ).replace("{plant}", variant).replace("{element}", variant)

        filename = f"{niche}_{variant.replace(' ', '-')}_{i+1:03d}.png"
        filepath = out_dir / filename

        if demo:
            img = generate_demo_image(label=f"{niche_data['name']}\n{variant}")
        else:
            click.echo(f"  [{i+1}/{count}] Generating: {variant} (DALL-E 3)...")
            img = generate_with_openai(prompt)
            if remove_bg:
                click.echo(f"  Removing background...")
                img = remove_background(img)

        img.save(filepath, "PNG")
        click.echo(f"  [{i+1}/{count}] Saved: {filename}")

    click.echo(f"\nDone! {count} images saved to {out_dir}")


@cli.command()
@click.option("--niche", required=True, help="Niche ID to package")
def package(niche):
    """Package generated images into a sellable ZIP bundle."""
    niche_data = get_niche(niche)
    src_dir = OUTPUT_DIR / niche

    if not src_dir.exists():
        raise click.ClickException(f"No images found for '{niche}'. Run 'generate' first.")

    images = sorted(src_dir.glob("*.png"))
    if not images:
        raise click.ClickException(f"No PNG images in {src_dir}")

    BUNDLES_DIR.mkdir(parents=True, exist_ok=True)
    bundle_name = f"ClipForge-{niche_data['name'].replace(' ', '-')}-Bundle"
    zip_path = BUNDLES_DIR / f"{bundle_name}.zip"

    # Create preview grid
    from PIL import Image
    preview_size = 200
    cols = min(5, len(images))
    rows = (len(images) + cols - 1) // cols
    preview = Image.new("RGBA", (cols * preview_size, rows * preview_size), (255, 255, 255, 255))

    for idx, img_path in enumerate(images):
        img = Image.open(img_path).resize((preview_size, preview_size), Image.LANCZOS)
        col = idx % cols
        row = idx // cols
        preview.paste(img, (col * preview_size, row * preview_size), img)

    preview_path = BUNDLES_DIR / f"{bundle_name}-preview.png"
    preview.save(preview_path, "PNG")
    click.echo(f"Preview grid saved: {preview_path}")

    # Create ZIP
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for img_path in images:
            zf.write(img_path, f"{bundle_name}/{img_path.name}")
        # Include a license file
        license_text = dedent(f"""\
            {bundle_name}
            Created with ClipForge

            LICENSE:
            - Personal and commercial use allowed
            - No resale of individual elements as-is
            - May be used in unlimited personal and commercial projects
            - No credit required (but appreciated!)

            Thank you for your purchase!
        """)
        zf.writestr(f"{bundle_name}/LICENSE.txt", license_text)

    click.echo(f"Bundle created: {zip_path} ({len(images)} images)")
    return zip_path


@cli.command()
@click.option("--niche", required=True, help="Niche ID to generate listing for")
def listing(niche):
    """Generate SEO-optimized Etsy listing text."""
    niche_data = get_niche(niche)

    title = f"{niche_data['name']} Clipart Bundle PNG | {niche_data['bundle_size']}+ Digital Elements | Commercial Use"
    if len(title) > 140:
        title = title[:137] + "..."

    description = dedent(f"""\
        {niche_data['name']} Clip Art Bundle - {niche_data['bundle_size']}+ High-Quality PNG Elements

        Instantly download this beautiful collection of {niche_data['description'].lower()} elements! Perfect for:

        - Invitations & greeting cards
        - Planners & journal stickers
        - Scrapbooking & paper crafts
        - Social media graphics
        - Website & blog design
        - T-shirt & merchandise design
        - Educational materials

        WHAT YOU GET:
        - {niche_data['bundle_size']}+ individual PNG files
        - High resolution (1024x1024 px, 300 DPI)
        - Transparent backgrounds
        - Instant digital download
        - Commercial use license included

        FILE FORMAT:
        - PNG files with transparent backgrounds
        - Packaged in a convenient ZIP file
        - Compatible with Canva, Photoshop, Illustrator, Procreate, and more

        LICENSE:
        - Personal and commercial use
        - Use in unlimited projects
        - No credit required
        - Cannot be resold as-is

        PLEASE NOTE:
        - This is a DIGITAL product - no physical items will be shipped
        - Colors may vary slightly depending on your screen settings
        - Files are delivered via Etsy's instant download system

        Need a custom variation? Message us!
    """)

    tags = niche_data["etsy_tags"][:13]  # Etsy allows max 13 tags

    click.echo("=" * 60)
    click.echo("ETSY LISTING - SEO OPTIMIZED")
    click.echo("=" * 60)
    click.echo(f"\nTITLE:\n{title}")
    click.echo(f"\nPRICE: {niche_data['price_range']}")
    click.echo(f"\nTAGS:\n{', '.join(tags)}")
    click.echo(f"\nDESCRIPTION:\n{description}")

    # Save listing to file
    listing_dir = BUNDLES_DIR / "listings"
    listing_dir.mkdir(parents=True, exist_ok=True)
    listing_file = listing_dir / f"{niche}-listing.json"
    with open(listing_file, "w") as f:
        json.dump({
            "niche": niche,
            "title": title,
            "price_range": niche_data["price_range"],
            "tags": tags,
            "description": description,
        }, f, indent=2)
    click.echo(f"\nListing saved to: {listing_file}")


@cli.command()
def generate_all():
    """Generate demo images and listings for all niches."""
    niches = load_niches()
    for niche_data in niches:
        niche_id = niche_data["id"]
        click.echo(f"\n{'='*60}")
        click.echo(f"Processing: {niche_data['name']}")
        click.echo(f"{'='*60}")

        # Generate demo images
        ctx = click.Context(generate)
        ctx.invoke(generate, niche=niche_id, count=niche_data["bundle_size"], demo=True, remove_bg=False)

        # Package bundle
        ctx = click.Context(package)
        ctx.invoke(package, niche=niche_id)

        # Generate listing
        ctx = click.Context(listing)
        ctx.invoke(listing, niche=niche_id)

    click.echo(f"\n\nAll {len(niches)} niches processed!")


if __name__ == "__main__":
    cli()
