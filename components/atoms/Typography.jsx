export default function Typography({ as: Tag = 'h2', children, id }) {
  return <Tag id={id} className="heading">{children}</Tag>;
}
