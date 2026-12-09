'use client';
import { useState } from 'react';
import SearchForm from '../molecules/SearchForm';
import HeritageCard from '../molecules/HeritageCard';
export default function HeritageGrid({ sites }) {
  const [query, setQuery] = useState('');
  const term = query.trim().toLowerCase();
  const filtered = sites.filter(s =>
    `${s.name} ${s.location} ${s.category}`.toLowerCase().includes(term));
  return <div>
    <SearchForm query={query} onChange={setQuery} />
    <p className="count" role="status">{filtered.length} destinations found</p>
    <div className="heritage-grid">
      {filtered.map(site => <HeritageCard key={site.id} site={site} />)}
    </div>
    {!filtered.length && <p>No destinations match your search. Try another term.</p>}
  </div>;
}
