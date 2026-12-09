import { sitePath } from '../../lib/path';
export default function SiteImage({ src, alt, eager = false }) {
  const variants = [480, 800].map(w => `${sitePath(src.replace('.webp', `-${w}.webp`))} ${w}w`).join(', ') + ', ' + sitePath(src) + ' 1000w';
  return <img className="site-image" src={sitePath(src)} srcSet={variants}
    sizes="(max-width: 639px) calc(100vw - 32px), (max-width: 1023px) 100vw, 800px"
    alt={alt} width="1000" height="620" loading={eager ? 'eager' : 'lazy'}
    decoding="async" fetchpriority={eager ? 'high' : 'auto'} />;
}
