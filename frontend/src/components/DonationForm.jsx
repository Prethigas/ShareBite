import { useState } from "react";

const EMPTY = { food_name: "", quantity: "", address: "", pickup_before: "" };

export default function DonationForm({ onSubmit }) {
  const [form, setForm] = useState(EMPTY);
  const set = (key) => (e) => setForm({ ...form, [key]: e.target.value });

  const submit = (e) => {
    e.preventDefault();
    onSubmit(form);
    setForm(EMPTY);
  };

  return (
    <form className="card" onSubmit={submit}>
      <h3>🍲 Share surplus food</h3>
      <input placeholder="Food (e.g. Veg biryani)" value={form.food_name} onChange={set("food_name")} required />
      <input placeholder="Quantity (e.g. 20 meals)" value={form.quantity} onChange={set("quantity")} required />
      <input placeholder="Pickup address" value={form.address} onChange={set("address")} required />
      <label>Pickup before</label>
      <input type="datetime-local" value={form.pickup_before} onChange={set("pickup_before")} required />
      <button>Post donation</button>
    </form>
  );
}
