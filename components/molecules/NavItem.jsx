import { sitePath } from "../../lib/path";
export default function NavItem({ href, children }) {
  return <a className="nav-item" href={sitePath(href)}>{children}</a>;
}
