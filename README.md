# ClipForge - AI Clip Art Etsy Store

Generate, package, and sell AI clip art bundles on Etsy. Near-zero marginal cost, fully passive once listed.

## Features

- **Prompt Library**: 10 curated niches with optimized prompts for clip art generation
- **Image Pipeline**: Generate clip art with DALL-E 3 or Stable Diffusion, automatic background removal
- **Bundle Packager**: Create ready-to-sell ZIP bundles with preview images
- **Etsy SEO Generator**: Auto-generate optimized titles, descriptions, and tags for Etsy listings
- **Preview Website**: GitHub Pages storefront showcasing all bundles

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Generate clip art (demo mode - uses placeholder images)
python clipforge.py generate --niche watercolor-flowers --count 10 --demo

# Generate with DALL-E 3
export OPENAI_API_KEY=your_key
python clipforge.py generate --niche watercolor-flowers --count 10

# Package a bundle
python clipforge.py package --niche watercolor-flowers

# Generate Etsy listing text
python clipforge.py listing --niche watercolor-flowers
```

## Niches

1. Watercolor Flowers
2. Kawaii Animals
3. Vintage Botanical
4. Boho Celestial
5. Farmhouse Rustic
6. Pastel Rainbow
7. Tropical Summer
8. Christmas Holiday
9. Back to School
10. Wedding Elegant

## Revenue Model

- Average Etsy clip art bundle: $3-8 per sale
- Top sellers: 50-200+ sales/month per listing
- Target: 10 listings x 50 sales x $5 = $2,500/month
- Cost: ~$0.04 per image (DALL-E 3) = ~$4 per 100-image bundle

## License

MIT
