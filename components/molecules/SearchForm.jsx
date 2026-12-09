'use client';
import Button from '../atoms/Button';
export default function SearchForm({ query, onChange }) {
  return <form className="search" role="search" onSubmit={e => e.preventDefault()}>
    <label htmlFor="search">Find a destination</label>
    <div className="search-row">
      <input id="search" type="search" value={query}
        onChange={e => onChange(e.target.value)} placeholder="Try Bolinao" />
      <Button type="button" onClick={() => onChange('')}>Clear</Button>
    </div>
  </form>;
}
