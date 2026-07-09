# Deployment Guide - Digital Noir NFT Portfolio

## Pre-Deployment Checklist

### 1. Asset Management

**CRITICAL**: The project currently contains 325MB of optimized images in `client/public/assets/optimized/`. This will cause deployment timeouts if not handled properly.

#### Recommended Approach: Upload to CDN

```bash
# Upload all optimized images to S3/CDN
cd /home/ubuntu/nft-web3-portfolio/client/public/assets/optimized

# Upload thumbnails
cd thumbnails
for file in *.webp; do
  manus-upload-file "$file"
done

# Upload WebP images
cd ../webp
for file in *.webp; do
  manus-upload-file "$file"
done

# Upload AVIF images
cd ../avif
for file in *.avif; do
  manus-upload-file "$file"
done
```

After uploading, update the manifest.json with CDN URLs:

```json
{
  "thumbnail": "https://files.manuscdn.com/path/to/thumbnail.webp",
  "srcset": {
    "webp": {
      "320": "https://files.manuscdn.com/path/to/image_320w.webp",
      ...
    }
  }
}
```

#### Alternative: Use External Storage

- Upload to Cloudinary, Imgix, or similar CDN
- Update manifest.json with external URLs
- Remove local images from `client/public/assets/optimized/`

### 2. Web3 Configuration

Update `client/src/lib/web3.ts` with your actual values:

```typescript
export const config = getDefaultConfig({
  appName: 'Digital Noir Collection',
  projectId: 'YOUR_ACTUAL_WALLETCONNECT_PROJECT_ID', // Get from https://cloud.walletconnect.com/
  chains: [mainnet, sepolia],
  ssr: false,
});

export const CONTRACT_CONFIG = {
  mainnet: {
    address: '0xYourActualContractAddress',
    chainId: 1,
    standard: 'ERC-721',
  },
};
```

### 3. Environment Variables

No environment variables are required for the current setup. All configuration is in source files.

If you add backend features later, create `.env`:

```bash
# WalletConnect
VITE_WALLETCONNECT_PROJECT_ID=your_project_id

# Contract addresses
VITE_MAINNET_CONTRACT=0x...
VITE_SEPOLIA_CONTRACT=0x...

# Optional: Analytics, monitoring, etc.
```

## Deployment Steps

### Option 1: Manus Platform (Recommended)

1. **Prepare assets** (upload to CDN as described above)

2. **Create checkpoint**
   ```bash
   # In Manus UI or via CLI
   pnpm build
   ```

3. **Publish**
   - Click "Publish" button in Manus dashboard
   - Your site will be live at `https://your-project.manus.space`

4. **Custom domain** (optional)
   - Go to Settings → Domains in Manus UI
   - Add your custom domain
   - Follow DNS configuration instructions

### Option 2: Vercel

1. **Prepare repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

2. **Deploy to Vercel**
   ```bash
   # Install Vercel CLI
   npm i -g vercel

   # Deploy
   vercel
   ```

3. **Configure build settings** (if needed)
   - Build Command: `pnpm build`
   - Output Directory: `dist`
   - Install Command: `pnpm install`

### Option 3: Netlify

1. **Build locally**
   ```bash
   pnpm build
   ```

2. **Deploy**
   ```bash
   # Install Netlify CLI
   npm i -g netlify-cli

   # Deploy
   netlify deploy --prod --dir=dist
   ```

### Option 4: Traditional Hosting

1. **Build**
   ```bash
   pnpm build
   ```

2. **Upload `dist/` directory** to your hosting provider

3. **Configure server**
   - Ensure all routes serve `index.html` (for client-side routing)
   - Enable gzip/brotli compression
   - Set cache headers for static assets

## Post-Deployment

### 1. Test Core Functionality

- [ ] Artboard loads with all artworks
- [ ] Drag to pan works smoothly
- [ ] Scroll to zoom functions correctly
- [ ] Artwork detail view opens and closes
- [ ] Navigation between pages works
- [ ] Wallet connection works (if configured)

### 2. Performance Check

Run Lighthouse audit:
- Performance: Target 90+
- Accessibility: Target 95+
- Best Practices: Target 95+
- SEO: Target 90+

### 3. Browser Testing

Test on:
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Android)

### 4. Web3 Integration

If you've configured contracts:
- [ ] Test wallet connection on mainnet
- [ ] Test wallet connection on testnet
- [ ] Verify "View on chain" links work
- [ ] Test collect/mint functionality (on testnet first!)

## Troubleshooting

### Images not loading

**Problem**: 404 errors for image assets

**Solution**: 
- Verify manifest.json URLs are correct
- Check that images are uploaded to CDN
- Ensure CORS is configured on CDN

### Wallet connection fails

**Problem**: WalletConnect errors

**Solution**:
- Verify WalletConnect Project ID is correct
- Check that project is active on WalletConnect dashboard
- Ensure correct chain IDs are configured

### Build fails

**Problem**: Build errors or timeouts

**Solution**:
- Check that all dependencies are installed
- Verify TypeScript has no errors: `pnpm check`
- Remove large files from `client/public/` before building

### Routing doesn't work

**Problem**: 404 on page refresh

**Solution**:
- Configure server to serve `index.html` for all routes
- For Netlify: Add `_redirects` file
- For Vercel: Add `vercel.json` with rewrites

## Monitoring

### Analytics

The project includes Manus analytics by default. To add custom analytics:

1. **Google Analytics**
   ```html
   <!-- Add to client/index.html -->
   <script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
   ```

2. **Plausible/Fathom**
   ```html
   <!-- Add to client/index.html -->
   <script defer data-domain="yourdomain.com" src="https://plausible.io/js/script.js"></script>
   ```

### Error Tracking

Consider adding Sentry or similar:

```bash
pnpm add @sentry/react
```

```typescript
// In client/src/main.tsx
import * as Sentry from "@sentry/react";

Sentry.init({
  dsn: "YOUR_SENTRY_DSN",
  environment: import.meta.env.MODE,
});
```

## Maintenance

### Updating Artworks

1. Add new images to optimization pipeline
2. Re-run `scripts/optimize_images.py`
3. Upload new images to CDN
4. Update manifest.json
5. Redeploy

### Updating Contract

1. Update `client/src/lib/web3.ts` with new contract address
2. Update mint logic in `client/src/pages/Home.tsx`
3. Test on testnet
4. Deploy to production

### Updating Design

1. Modify `client/src/index.css` for theme changes
2. Update components as needed
3. Test thoroughly
4. Deploy

## Security Considerations

- [ ] Never commit private keys or sensitive data
- [ ] Use environment variables for API keys
- [ ] Validate all user inputs
- [ ] Test contract interactions on testnet first
- [ ] Implement rate limiting if adding backend
- [ ] Keep dependencies updated
- [ ] Monitor for security advisories

## Support

For issues with:
- **Manus platform**: https://help.manus.im
- **Web3 integration**: Check wagmi/RainbowKit docs
- **General React/Vite**: Check official documentation

---

**Last Updated**: 2026-02-07
**Version**: 1.0.0
