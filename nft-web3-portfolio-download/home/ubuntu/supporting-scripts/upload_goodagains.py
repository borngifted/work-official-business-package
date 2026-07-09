#!/usr/bin/env python3
"""Upload all Goodagains images to CDN and update manifest."""
import subprocess
import os
import json

BASE_DIR = "/home/ubuntu/nft-web3-portfolio/client/public/assets/goodagains-new"
MANIFEST_FILE = os.path.join(BASE_DIR, "manifest.json")
MAP_FILE = "/home/ubuntu/cdn_goodagains_map.json"
BATCH_SIZE = 30

def upload_batch(files, cwd):
    """Upload a batch of files and return mapping dict."""
    mapping = {}
    try:
        result = subprocess.run(
            ["manus-upload-file"] + files,
            capture_output=True, text=True, timeout=300,
            cwd=cwd
        )
        output = result.stdout + result.stderr
        for line in output.split('\n'):
            if '[SUCCESS]' in line and '->' in line:
                parts = line.split('[SUCCESS]')[1].strip().split(' -> ')
                if len(parts) == 2:
                    fname = parts[0].strip()
                    url = parts[1].strip()
                    mapping[fname] = url
    except subprocess.TimeoutExpired:
        print(f"  TIMEOUT on batch, retrying individually...")
        for f in files:
            try:
                result = subprocess.run(
                    ["manus-upload-file", f],
                    capture_output=True, text=True, timeout=120,
                    cwd=cwd
                )
                output = result.stdout + result.stderr
                for line in output.split('\n'):
                    if '[SUCCESS]' in line and '->' in line:
                        parts = line.split('[SUCCESS]')[1].strip().split(' -> ')
                        if len(parts) == 2:
                            fname = parts[0].strip()
                            url = parts[1].strip()
                            mapping[fname] = url
            except Exception as e:
                print(f"  FAILED: {f} - {e}")
    return mapping

# Upload each tier
all_mappings = {}  # local_path -> cdn_url

for tier in ["common", "rare", "legendary"]:
    tier_dir = os.path.join(BASE_DIR, tier)
    files = sorted(os.listdir(tier_dir))
    total = len(files)
    print(f"\n=== Uploading {tier}: {total} files ===")
    
    for i in range(0, total, BATCH_SIZE):
        batch = files[i:i+BATCH_SIZE]
        batch_num = i // BATCH_SIZE + 1
        total_batches = (total + BATCH_SIZE - 1) // BATCH_SIZE
        print(f"  Batch {batch_num}/{total_batches} ({len(batch)} files)...")
        
        mappings = upload_batch(batch, tier_dir)
        # Map with full local path
        for fname, url in mappings.items():
            local_path = f"/assets/goodagains-new/{tier}/{fname}"
            all_mappings[local_path] = url
        
        print(f"    Mapped {len(mappings)} files (total: {len(all_mappings)})")

# Save mapping
with open(MAP_FILE, 'w') as f:
    json.dump(all_mappings, f, indent=2)

print(f"\nTotal mappings: {len(all_mappings)}")

# Update manifest
with open(MANIFEST_FILE, 'r') as f:
    manifest = json.load(f)

replaced = 0
missing = 0
for char in manifest['characters']:
    img_path = char.get('image', '')
    if img_path in all_mappings:
        char['image'] = all_mappings[img_path]
        replaced += 1
    elif img_path and img_path.startswith('/assets/'):
        missing += 1
        print(f"  Missing: {img_path}")

with open(MANIFEST_FILE, 'w') as f:
    json.dump(manifest, f, indent=2)

print(f"\nManifest updated: {replaced} replaced, {missing} missing")
if manifest['characters']:
    print(f"First character image: {manifest['characters'][0]['image'][:80]}...")
