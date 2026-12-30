import React, { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import api, { errorText } from "../api";

export const CATEGORIES = ["Electronics", "Vehicles", "Property", "Furniture", "Fashion", "Services", "Other"];
const rupees = (n) => "₹" + Number(n).toLocaleString("en-IN");

// Reusable hook: GET a URL and track data and errors
function useGet(url) {
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => {
    let active = true; // ignore late replies
    setData(null); setError("");
    api.get(url).then((r) => active && setData(r.data)).catch((e) => active && setError(errorText(e)));
    return () => { active = false; };
  }, [url]);
  return { data, setData, error, setError };
}

const Card = ({ ad, children }) => (
  <article className="card">
    <Link to={`/ads/${ad.id}`}>
      <img src={ad.image} alt={ad.title} />
      <h3>{ad.title}</h3>
    </Link>
    <span className="price">{rupees(ad.price)}</span>
    <p>{ad.category}, {ad.location}</p>
    {children}
  </article>
);

export function Home() {
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("");
  const [query, setQuery] = useState("");
  const { data, error } = useGet(`/ads/?${new URLSearchParams({ search: query, category })}`);
  return (
    <>
      <h1>Find it nearby, sell it today</h1>
      <form className="search" onSubmit={(e) => { e.preventDefault(); setQuery(search); }}>
        <input placeholder="Search title or location" value={search} onChange={(e) => setSearch(e.target.value)} />
        <select value={category} onChange={(e) => setCategory(e.target.value)}>
          <option value="">All categories</option>
          {CATEGORIES.map((c) => <option key={c}>{c}</option>)}
        </select>
        <button className="btn">Search</button>
      </form>
      {error && <p className="error">{error}</p>}
      {!data && !error && <p>Loading…</p>}
      {data?.length === 0 && <p>No advertisements found. Try another search or post one.</p>}
      <div className="grid">{data?.map((ad) => <Card key={ad.id} ad={ad} />)}</div>
    </>
  );
}

export function Details() {
  const { id } = useParams();
  const { data: ad, error } = useGet(`/ads/${id}/`);
  if (error) return <p className="error">{error}</p>;
  if (!ad) return <p>Loading…</p>;
  return (
    <div className="details">
      <img src={ad.image} alt={ad.title} />
      <div>
        <h1>{ad.title}</h1>
        <span className="price">{rupees(ad.price)}</span>
        <p>{ad.description}</p>
        <p>Category: {ad.category}<br />Location: {ad.location}<br />Seller: {ad.owner}</p>
      </div>
    </div>
  );
}

export function MyAds() {
  const { data, setData, error, setError } = useGet("/ads/?mine=true");
  const remove = async (id) => {
    if (!window.confirm("Delete this advertisement?")) return;
    try {
      await api.delete(`/ads/${id}/`);
      setData((list) => list.filter((a) => a.id !== id));
    } catch (e) { setError(errorText(e)); }
  };
  return (
    <>
      <h1>My advertisements</h1>
      {error && <p className="error">{error}</p>}
      {data?.length === 0 && <p>You have no ads yet. <Link to="/add">Add one</Link></p>}
      <div className="grid">
        {data?.map((ad) => (
          <Card key={ad.id} ad={ad}>
            <Link className="btn" to={`/edit/${ad.id}`}>Edit</Link>{" "}
            <button className="plain" onClick={() => remove(ad.id)}>Delete</button>
          </Card>
        ))}
      </div>
    </>
  );
}
