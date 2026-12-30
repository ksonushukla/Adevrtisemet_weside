import React, { useState } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Routes, Route, Link, NavLink, Navigate, useNavigate } from "react-router-dom";
import api from "./api";
import { Home, Details, MyAds } from "./pages/Ads";
import AdForm from "./pages/AdForm";
import { Auth, Profile } from "./pages/Account";
import "./styles.css";

function App() {
  const [loggedIn, setLoggedIn] = useState(!!sessionStorage.getItem("token"));
  const navigate = useNavigate();

  const onLogin = (token) => {
    sessionStorage.setItem("token", token);
    setLoggedIn(true);
    navigate("/");
  };
  const logout = async () => {
    try { await api.post("/auth/logout/"); } catch { /* still log out locally */ }
    sessionStorage.removeItem("token");
    setLoggedIn(false);
    navigate("/login");
  };
  // Protected route: visitors are sent to login
  const guard = (page) => (loggedIn ? page : <Navigate to="/login" />);

  return (
    <>
      <nav>
        <Link to="/" className="logo">AdBoard</Link>
        <NavLink to="/">Home</NavLink>
        {loggedIn ? (
          <>
            <NavLink to="/my-ads">My ads</NavLink>
            <NavLink to="/profile">Profile</NavLink>
            <Link to="/add" className="btn">Add advertisement</Link>
            <button className="plain" onClick={logout}>Logout</button>
          </>
        ) : (
          <>
            <NavLink to="/login">Login</NavLink>
            <Link to="/register" className="btn">Register</Link>
          </>
        )}
      </nav>
      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/ads/:id" element={<Details />} />
          <Route path="/login" element={<Auth key="login" onLogin={onLogin} />} />
          <Route path="/register" element={<Auth key="register" isRegister onLogin={onLogin} />} />
          <Route path="/add" element={guard(<AdForm key="add" />)} />
          <Route path="/edit/:id" element={guard(<AdForm key="edit" />)} />
          <Route path="/my-ads" element={guard(<MyAds />)} />
          <Route path="/profile" element={guard(<Profile />)} />
          <Route path="*" element={<p>Page not found.</p>} />
        </Routes>
      </main>
    </>
  );
}
createRoot(document.getElementById("root")).render(<BrowserRouter><App /></BrowserRouter>);
