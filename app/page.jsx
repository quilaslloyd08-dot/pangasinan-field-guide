import { sites } from '../data/heritage';
import Button from '../components/atoms/Button';
import Typography from '../components/atoms/Typography';
import SiteImage from '../components/atoms/SiteImage';
import HeritageGrid from '../components/organisms/HeritageGrid';
export default function Home() {
  return <main id="main" className="wrap">
    <section className="hero">
      <div className="hero-copy"><p className="eyebrow">A LOCAL HERITAGE COLLECTION / 01</p>
        <Typography as="h1">Discover Pangasinan, one place at a time.</Typography>
        <p>From island landscapes to historic landmarks and natural springs, explore the province at your own pace.</p>
        <Button href="#destinations">Explore destinations</Button>
      </div>
      <SiteImage src="/images/bolinao-coast.webp" alt="Illustration of the Bolinao coastal landscape" eager />
    </section>
    <section id="destinations" className="collection">
      <p className="eyebrow">THE COLLECTION / 03 PLACES</p>
      <Typography id="collection-heading">Find your next discovery.</Typography>
      <HeritageGrid sites={sites} />
    </section>
  </main>;
}
