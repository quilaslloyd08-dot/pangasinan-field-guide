import { sitePath } from "../../lib/path";
import SiteImage from '../atoms/SiteImage';
import Icon from '../atoms/Icon';
export default function HeritageCard({ site }) {
  return <article className="heritage-card">
    <SiteImage src={site.image} alt={site.alt} />
    <div className="card-body">
      <p className="eyebrow">{site.category}</p>
      <h3>{site.name}</h3><p className="location">{site.location}, Pangasinan</p>
      <p>{site.description}</p>
      <a className="detail-link" href={sitePath(`/heritage/${site.id}/`)}>
        Explore {site.name} <Icon />
      </a>
    </div>
  </article>;
}
