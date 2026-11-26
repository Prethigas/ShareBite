import { useState } from "react";
import AuthForm from "./components/AuthForm";
import Dashboard from "./components/Dashboard";

const KEY = "sharebite_auth";

export default function App() {
  const [auth, setAuth] = useState(() => JSON.parse(localStorage.getItem(KEY) || "null"));

  const login = (data) => {
    localStorage.setItem(KEY, JSON.stringify(data));
    setAuth(data);
  };
  const logout = () => {
    localStorage.removeItem(KEY);
    setAuth(null);
  };

  return (
    <div className="container">
      <h1>🍱 ShareBite</h1>
      <p className="tag">Share extra food. Feed someone in need.</p>
      {auth ? <Dashboard auth={auth} onLogout={logout} /> : <AuthForm onLogin={login} />}
    </div>
  );
}
