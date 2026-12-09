import { sitePath } from "../../lib/path";
export default function Button({ children, href, ...props }) {
  return href ? <a className="button" href={sitePath(href)}>{children}</a>
    : <button className="button" {...props}>{children}</button>;
}
