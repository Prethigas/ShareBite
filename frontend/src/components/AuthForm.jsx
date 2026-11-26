import { useState } from "react";
import { api } from "../services/api";

const INITIAL = { username: "", password: "", email: "", phone: "", role: "donor" };

export default function AuthForm({ onLogin }) {
  const [mode, setMode] = useState("login");
  const [form, setForm] = useState(INITIAL);
  const [error, setError] = useState("");
  const isRegister = mode === "register";
  const set = (key) => (e) => setForm({ ...form, [key]: e.target.value });

  const submit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      if (isRegister) await api("/register/", { method: "POST", body: form });
      const body = { username: form.username, password: form.password };
      onLogin(await api("/login/", { method: "POST", body }));
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <form className="card" onSubmit={submit}>
      <h2>{isRegister ? "Create account" : "Login"}</h2>
      <input placeholder="Username" value={form.username} onChange={set("username")} required />
      <input type="password" placeholder="Password (min 6)" value={form.password} onChange={set("password")} required />
      {isRegister && (
        <>
          <input type="email" placeholder="Email" value={form.email} onChange={set("email")} />
          <input placeholder="Phone" value={form.phone} onChange={set("phone")} />
          <select value={form.role} onChange={set("role")}>
            <option value="donor">I want to donate food (Donor)</option>
            <option value="volunteer">I want to deliver food (Volunteer)</option>
          </select>
        </>
      )}
      {error && <p className="err">{error}</p>}
      <button>{isRegister ? "Register" : "Login"}</button>
      <p className="link" onClick={() => setMode(isRegister ? "login" : "register")}>
        {isRegister ? "Have an account? Login" : "New here? Register"}
      </p>
    </form>
  );
}
