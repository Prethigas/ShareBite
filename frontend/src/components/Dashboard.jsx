import { useEffect, useState } from "react";
import { api } from "../services/api";
import DonationCard from "./DonationCard";
import DonationForm from "./DonationForm";
import StatsPanel from "./StatsPanel";

export default function Dashboard({ auth, onLogout }) {
  const { token, user } = auth;
  const [items, setItems] = useState([]);
  const [stats, setStats] = useState(null);
  const [error, setError] = useState("");

  const load = async () => {
    try {
      setItems(await api("/donations/", { token }));
      if (user.role === "admin") setStats(await api("/stats/", { token }));
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => {
    load();
  }, []);

  const run = async (request) => {
    try {
      setError("");
      await request();
      await load();
    } catch (err) {
      setError(err.message);
    }
  };

  const create = (body) => run(() => api("/donations/", { method: "POST", body, token }));
  const accept = (id) => run(() => api(`/donations/${id}/accept/`, { method: "POST", body: {}, token }));
  const remove = (id) => run(() => api(`/donations/${id}/`, { method: "DELETE", token }));
  const deliver = (id) => {
    const to = window.prompt("Delivered to (shelter / family / orphanage)?");
    if (to !== null) run(() => api(`/donations/${id}/deliver/`, { method: "POST", body: { delivered_to: to }, token }));
  };

  return (
    <>
      <div className="bar">
        <span>👤 {user.username} <b className={`role ${user.role}`}>{user.role}</b></span>
        <button className="ghost" onClick={onLogout}>Logout</button>
      </div>
      {stats && <StatsPanel stats={stats} />}
      {user.role === "donor" && <DonationForm onSubmit={create} />}
      {error && <p className="err">{error}</p>}
      <h3>{user.role === "volunteer" ? "Pickups near you" : "Donations"}</h3>
      {items.length === 0 && <p className="muted">Nothing here yet.</p>}
      {items.map((d) => (
        <DonationCard key={d.id} donation={d} user={user} onAccept={accept} onDeliver={deliver} onRemove={remove} />
      ))}
    </>
  );
}
