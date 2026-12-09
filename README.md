# Pangasinan Field Guide — Activity 2

**Student:** John Lloyd, Quilas  
**Framework:** Next.js 14.2.35 (App Router, Static Site Generation)  
**Live website:** https://quilaslloyd08-dot.github.io/pangasinan-field-guide/  
**Repository:** https://github.com/quilaslloyd08-dot/pangasinan-field-guide

Explore Hundred Islands, Cape Bolinao Lighthouse, and Balungao Hot Spring in a mobile-first heritage guide.

## Development

Use Node.js 20 or 22. Run `npm install` and `npm run dev`, then open http://localhost:3000. Run `npm run build` to generate the static site in `out/`.

The project uses Atomic Design components in `components/` and keeps destination content in `data/heritage.js`. The GitHub Actions workflow deploys the static export and audits the public URL using mobile Lighthouse.
