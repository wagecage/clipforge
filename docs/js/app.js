// ClipForge - Bundle Data & Rendering

const BUNDLES = [
    {
        id: "watercolor-flowers",
        name: "Watercolor Flowers",
        description: "Delicate watercolor floral clip art — roses, peonies, dahlias, and more",
        count: 30,
        price: "$5.99",
        colors: ["#FFB6C1", "#F0E68C", "#DDA0DD", "#FFE4E1", "#FFDAB9", "#E6E6FA", "#FFC0CB", "#FFD700", "#FF69B4"],
        icons: ["🌹", "🌸", "🌺", "🌻", "💐", "🌷", "🌼", "🏵️", "💮"],
        tags: ["watercolor", "floral", "wedding", "botanical"]
    },
    {
        id: "kawaii-animals",
        name: "Kawaii Animals",
        description: "Adorable kawaii-style animal clip art — cats, dogs, bunnies, and friends",
        count: 30,
        price: "$4.99",
        colors: ["#FFD1DC", "#AEC6CF", "#B0E0E6", "#FFDAB9", "#D8BFD8", "#F0E68C", "#C1E1C1", "#FFB3BA", "#BAFFC9"],
        icons: ["🐱", "🐶", "🐰", "🐻", "🐼", "🦊", "🐧", "🦄", "🐨"],
        tags: ["kawaii", "cute", "animals", "chibi"]
    },
    {
        id: "vintage-botanical",
        name: "Vintage Botanical",
        description: "Classical botanical illustrations — ferns, eucalyptus, herbs, and mushrooms",
        count: 25,
        price: "$6.99",
        colors: ["#C1D5A4", "#A8C69F", "#D4B896", "#E8D5B7", "#B5C4B1", "#C9B99A", "#8FBC8F", "#BDB76B", "#DAC292"],
        icons: ["🌿", "🍃", "🌾", "🍂", "🍄", "🪴", "🌱", "🫒", "🌲"],
        tags: ["vintage", "botanical", "antique", "nature"]
    },
    {
        id: "boho-celestial",
        name: "Boho Celestial",
        description: "Mystical bohemian elements — moons, crystals, constellations, and more",
        count: 25,
        price: "$5.99",
        colors: ["#2C3E6B", "#4A3B6B", "#1A1A3E", "#3D2B56", "#2B4570", "#483D6B", "#1E2952", "#392F5A", "#2D3561"],
        icons: ["🌙", "⭐", "🔮", "🧿", "🦋", "🐍", "✨", "💫", "🌌"],
        tags: ["boho", "celestial", "mystical", "zodiac"]
    },
    {
        id: "farmhouse-rustic",
        name: "Farmhouse Rustic",
        description: "Country farmhouse elements — barns, mason jars, cotton flowers, and more",
        count: 30,
        price: "$4.99",
        colors: ["#D4A574", "#C4956A", "#B8860B", "#DEB887", "#D2B48C", "#BC8F8F", "#CD853F", "#C19A6B", "#A0826D"],
        icons: ["🏚️", "🫙", "🌻", "🐓", "🌾", "🪵", "🚜", "🪺", "🏡"],
        tags: ["farmhouse", "rustic", "country", "vintage"]
    },
    {
        id: "pastel-rainbow",
        name: "Pastel Rainbow",
        description: "Soft pastel rainbow elements — clouds, balloons, unicorns, and sweets",
        count: 30,
        price: "$4.99",
        colors: ["#FFB3BA", "#FFDFBA", "#FFFFBA", "#BAFFC9", "#BAE1FF", "#E8BAFF", "#FFC1E3", "#C1FFE0", "#FFE4C4"],
        icons: ["🌈", "☁️", "🎈", "🦋", "🍦", "🧁", "🎀", "💖", "⭐"],
        tags: ["pastel", "rainbow", "nursery", "kids"]
    },
    {
        id: "tropical-summer",
        name: "Tropical Summer",
        description: "Vibrant tropical elements — flamingos, palm leaves, pineapples, and more",
        count: 30,
        price: "$5.99",
        colors: ["#FF6B6B", "#4ECDC4", "#45B7D1", "#F7DC6F", "#FF8C42", "#98D8C8", "#FF6F61", "#6BCB77", "#FFD93D"],
        icons: ["🌴", "🦩", "🍍", "🌺", "🐠", "🥥", "🏄", "🐢", "🌊"],
        tags: ["tropical", "summer", "beach", "vibrant"]
    },
    {
        id: "christmas-holiday",
        name: "Christmas Holiday",
        description: "Festive Christmas elements — ornaments, wreaths, candy canes, and more",
        count: 30,
        price: "$5.99",
        colors: ["#C41E3A", "#2D5A27", "#B8860B", "#DC143C", "#228B22", "#8B0000", "#006400", "#CD5C5C", "#FFD700"],
        icons: ["🎄", "🎁", "🍬", "⛄", "❄️", "🦌", "🔔", "🌟", "🎅"],
        tags: ["christmas", "holiday", "festive", "winter"]
    },
    {
        id: "back-to-school",
        name: "Back to School",
        description: "School-themed elements — pencils, books, backpacks, and more",
        count: 30,
        price: "$3.99",
        colors: ["#FF6B6B", "#4ECDC4", "#45B7D1", "#F7DC6F", "#96CEB4", "#FF8C42", "#6BCB77", "#9B59B6", "#3498DB"],
        icons: ["✏️", "🍎", "🎒", "🌍", "📚", "🚌", "📝", "📏", "🖍️"],
        tags: ["school", "teacher", "education", "classroom"]
    },
    {
        id: "wedding-elegant",
        name: "Wedding Elegant",
        description: "Elegant wedding elements — rings, bouquets, champagne, and more",
        count: 25,
        price: "$7.99",
        colors: ["#F5E6CC", "#E8D5B7", "#F0E2D0", "#F7ECDE", "#EDE0D4", "#FAEBD7", "#F5DEB3", "#FFE4C4", "#FFF8DC"],
        icons: ["💍", "💐", "🥂", "🎂", "🕊️", "💌", "⛪", "👠", "🔔"],
        tags: ["wedding", "bridal", "elegant", "romantic"]
    }
];

function createBundleCard(bundle) {
    const card = document.createElement('div');
    card.className = 'bundle-card';

    // Create preview grid with colored tiles and icons
    const previewItems = bundle.icons.slice(0, 9).map((icon, i) => {
        const color = bundle.colors[i % bundle.colors.length];
        return `<div class="bundle-preview-item" style="background: ${color}">${icon}</div>`;
    }).join('');

    const tags = bundle.tags.map(t => `<span class="bundle-tag">${t}</span>`).join('');

    card.innerHTML = `
        <div class="bundle-preview">
            <div class="bundle-preview-grid">
                ${previewItems}
            </div>
        </div>
        <div class="bundle-info">
            <h3>${bundle.name}</h3>
            <p class="bundle-desc">${bundle.description}</p>
            <div class="bundle-meta">
                <span class="bundle-count">${bundle.count} elements</span>
                <span class="bundle-price">${bundle.price}</span>
            </div>
            <div class="bundle-tags">${tags}</div>
            <div class="bundle-actions">
                <a href="https://etsy.com" class="btn btn-sm" target="_blank">Buy on Etsy</a>
                <button class="btn btn-sm btn-outline" onclick="showPreview('${bundle.id}')">Preview</button>
            </div>
        </div>
    `;

    return card;
}

function showPreview(bundleId) {
    const bundle = BUNDLES.find(b => b.id === bundleId);
    if (!bundle) return;

    // Simple modal preview
    const overlay = document.createElement('div');
    overlay.style.cssText = 'position:fixed;top:0;left:0;right:0;bottom:0;background:rgba(0,0,0,0.7);z-index:1000;display:flex;align-items:center;justify-content:center;padding:24px;';
    overlay.onclick = () => overlay.remove();

    const modal = document.createElement('div');
    modal.style.cssText = 'background:white;border-radius:16px;padding:32px;max-width:600px;width:100%;max-height:80vh;overflow-y:auto;';
    modal.onclick = e => e.stopPropagation();

    const grid = bundle.icons.map((icon, i) => {
        const color = bundle.colors[i % bundle.colors.length];
        return `<div style="background:${color};border-radius:12px;padding:20px;text-align:center;font-size:2rem;">${icon}</div>`;
    }).join('');

    modal.innerHTML = `
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px;">
            <h2 style="font-family:'Playfair Display',serif;font-size:1.5rem;">${bundle.name}</h2>
            <button onclick="this.closest('div[style*=fixed]').remove()" style="background:none;border:none;font-size:1.5rem;cursor:pointer;">&times;</button>
        </div>
        <p style="color:#6B7280;margin-bottom:20px;">${bundle.description}</p>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:24px;">
            ${grid}
        </div>
        <p style="color:#6B7280;font-size:0.85rem;margin-bottom:20px;text-align:center;">
            Preview shows example elements. Actual bundle contains ${bundle.count} high-resolution PNG files.
        </p>
        <div style="text-align:center;">
            <a href="https://etsy.com" class="btn" target="_blank" style="display:inline-block;padding:12px 32px;background:#8B5CF6;color:white;text-decoration:none;border-radius:8px;font-weight:600;">
                Buy Now — ${bundle.price}
            </a>
        </div>
    `;

    overlay.appendChild(modal);
    document.body.appendChild(overlay);
}

// Render bundles
document.addEventListener('DOMContentLoaded', () => {
    const grid = document.getElementById('bundleGrid');
    BUNDLES.forEach(bundle => {
        grid.appendChild(createBundleCard(bundle));
    });
});
