import React, { useEffect, useState } from "react";
import api, { errorText } from "../api";

// Login and Register share one component
export function Auth({ isRegister, onLogin }) {
  const [error, setError] = useState("");
  const submit = async (e) => {
    e.preventDefault();
    const body = Object.fromEntries(new FormData(e.target));
    try {
      const { data } = await api.post(isRegister ? "/auth/register/" : "/auth/login/", body);
      onLogin(data.token);
    } catch (err) { setError(errorText(err)); }
  };
  return (
    <form className="panel" onSubmit={submit}>
      <h1>{isRegister ? "Register" : "Login"}</h1>
      {error && <p className="error">{error}</p>}
      <label>Username<input name="username" required /></label>
      {isRegister && <label>Email<input name="email" type="email" required /></label>}
      <label>Password<input name="password" type="password" minLength={isRegister ? 8 : 1} required /></label>
      <button className="btn">{isRegister ? "Create account" : "Login"}</button>
    </form>
  );
}

export function Profile() {
  const [user, setUser] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => {
    api.get("/auth/me/").then((r) => setUser(r.data)).catch((e) => setError(errorText(e)));
  }, []);
  if (!user) return <p>{error || "Loading…"}</p>;
  return (
    <div className="panel">
      <h1>{user.username}</h1>
      <p>Email: {user.email || "Not given"}</p>
      <p>Advertisements posted: {user.ad_count}</p>
    </div>
  );
}
