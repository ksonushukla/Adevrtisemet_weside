import React, { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import api, { errorText } from "../api";
import { CATEGORIES } from "./Ads";

const EMPTY = { title: "", description: "", price: "", category: "Other", location: "" };

// One form for both Add (POST) and Edit (PUT / PATCH)
export default function AdForm() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [form, setForm] = useState(EMPTY);
  const [image, setImage] = useState(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => { // when editing, fill the form with current values
    if (!id) return;
    api.get(`/ads/${id}/`)
      .then(({ data }) => setForm(Object.fromEntries(Object.keys(EMPTY).map((k) => [k, data[k]]))))
      .catch((e) => setError(errorText(e)));
  }, [id]);

  const change = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const submit = async (e) => {
    e.preventDefault();
    setBusy(true); setError("");
    const body = new FormData(); // needed for file upload
    Object.entries(form).forEach(([k, v]) => body.append(k, v));
    if (image) body.append("image", image);
    try {
      // new image: PUT replaces everything; same image: PATCH sends other fields
      const method = !id ? "post" : image ? "put" : "patch";
      await api[method](id ? `/ads/${id}/` : "/ads/", body);
      navigate("/my-ads");
    } catch (err) { setError(errorText(err)); setBusy(false); }
  };

  return (
    <form className="panel" onSubmit={submit}>
      <h1>{id ? "Edit advertisement" : "Add advertisement"}</h1>
      {error && <p className="error">{error}</p>}
      <label>Title<input name="title" value={form.title} onChange={change} maxLength={120} required /></label>
      <label>Description<textarea name="description" value={form.description} onChange={change} required /></label>
      <label>Price (₹)<input name="price" type="number" min="1" step="0.01" value={form.price} onChange={change} required /></label>
      <label>Category<select name="category" value={form.category} onChange={change}>
        {CATEGORIES.map((c) => <option key={c}>{c}</option>)}
      </select></label>
      <label>Location<input name="location" value={form.location} onChange={change} required /></label>
      <label>Product image (max 2 MB)<input type="file" accept="image/*" required={!id} onChange={(e) => setImage(e.target.files[0])} /></label>
      <button className="btn" disabled={busy}>{id ? "Save changes" : "Post advertisement"}</button>
    </form>
  );
}
