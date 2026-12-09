import { sitePath } from "../../lib/path";
import NavItem from '../molecules/NavItem';
export default function HeaderNavigation() {
  return <header className="site-header"><div className="wrap header-inner">
    <a className="brand" href={sitePath("/")}>PANGASINAN<span>FIELD GUIDE</span></a>
    <nav aria-label="Main navigation">
      <NavItem href={sitePath("/")}>Home</NavItem>
      <NavItem href="/#destinations">Destinations</NavItem>
      <NavItem href="#about">About</NavItem>
    </nav>
  </div></header>;
}
