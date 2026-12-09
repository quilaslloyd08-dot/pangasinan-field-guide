import { sites } from '../../../data/heritage';
import SiteImage from '../../../components/atoms/SiteImage';
import Typography from '../../../components/atoms/Typography';
import Button from '../../../components/atoms/Button';
export function generateStaticParams() {
  return sites.map(({ id }) => ({ id }));
}
export const dynamicParams = false;
export function generateMetadata({ params }) {
  const site = sites.find(s => s.id === params.id);
  return { title: `${site.name} | Pangasinan Field Guide`, description: site.description };
}
export default function Destination({ params }) {
  const site = sites.find(s => s.id === params.id);
  return <main id="main" className="wrap detail-page">
    <p className="eyebrow">{site.category}</p>
    <Typography as="h1">{site.name}</Typography>
    <p className="location">{site.location}, Pangasinan</p>
    <SiteImage src={site.image} alt={site.alt} eager />
    <p>{site.description}</p><p>{site.detail}</p>
    <Button href="/#destinations">Back to destinations</Button>
  </main>;
}
