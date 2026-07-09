#!/usr/bin/env python3
"""Update manifest.json to replace local paths with CDN URLs."""
import json

MAP_FILE = "/home/ubuntu/cdn_url_map.json"
MANIFEST_FILE = "/home/ubuntu/nft-web3-portfolio/client/public/assets/manifest.json"
OUTPUT_FILE = MANIFEST_FILE  # Overwrite in place

# Load URL mapping
with open(MAP_FILE, 'r') as f:
    url_map = json.load(f)

# Load manifest
with open(MANIFEST_FILE, 'r') as f:
    manifest = json.load(f)

replaced = 0
missing = 0
missing_paths = []

for artwork in manifest['artworks']:
    # Update thumbnail
    thumb_path = artwork.get('thumbnail', '')
    if thumb_path in url_map:
        artwork['thumbnail'] = url_map[thumb_path]
        replaced += 1
    elif thumb_path and thumb_path.startswith('/assets/'):
        missing += 1
        missing_paths.append(thumb_path)
    
    # Update srcset
    srcset = artwork.get('srcset', {})
    for fmt in ['webp', 'avif']:
        if fmt in srcset:
            for size, path in list(srcset[fmt].items()):
                if path in url_map:
                    srcset[fmt][size] = url_map[path]
                    replaced += 1
                elif path and path.startswith('/assets/'):
                    missing += 1
                    missing_paths.append(path)

# Save updated manifest
with open(OUTPUT_FILE, 'w') as f:
    json.dump(manifest, f, indent=2)

print(f"Replaced: {replaced} paths")
print(f"Missing: {missing} paths")
if missing_paths:
    print(f"\nFirst 10 missing paths:")
    for p in missing_paths[:10]:
        print(f"  {p}")

# Verify first artwork
a = manifest['artworks'][0]
print(f"\nVerification - first artwork thumbnail: {a['thumbnail'][:80]}...")
print(f"Verification - first artwork webp 320: {a['srcset']['webp']['320'][:80]}...")
