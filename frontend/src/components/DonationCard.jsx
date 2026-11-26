export default function DonationCard({ donation: d, user, onAccept, onDeliver, onRemove }) {
  const isVolunteer = user.role === "volunteer";
  return (
    <div className="card item">
      <div>
        <b>{d.food_name}</b> · {d.quantity}
        <div className="muted">📍 {d.address}</div>
        <div className="muted">
          ⏰ {new Date(d.pickup_before).toLocaleString()} · by {d.donor_name}
        </div>
        {d.volunteer_name && <div className="muted">🚴 {d.volunteer_name}</div>}
        {d.delivered_to && <div className="muted">❤️ Delivered to: {d.delivered_to}</div>}
      </div>
      <div className="actions">
        <span className={`badge ${d.status}`}>{d.status}</span>
        {isVolunteer && d.status === "available" && <button onClick={() => onAccept(d.id)}>Accept</button>}
        {isVolunteer && d.status === "accepted" && d.volunteer === user.id && (
          <button onClick={() => onDeliver(d.id)}>Delivered</button>
        )}
        {!isVolunteer && <button className="del" onClick={() => onRemove(d.id)}>✕</button>}
      </div>
    </div>
  );
}
