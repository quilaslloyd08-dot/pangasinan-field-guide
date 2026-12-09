import './globals.css';
import HeaderNavigation from '../components/organisms/HeaderNavigation';
export const metadata = {
  title: 'Pangasinan Field Guide',
  description: 'Discover three heritage destinations in Pangasinan.'
};
export default function RootLayout({ children }) {
  return <html lang="en"><body>
    <a className="skip" href="#main">Skip to content</a>
    <HeaderNavigation />{children}
    <footer className="wrap footer" id="about">
      <strong>Pangasinan Field Guide</strong>
      <p>Educational showcase. Destination visuals are AI-generated illustrations, not verified photographs.</p>
    </footer>
  </body></html>;
}
