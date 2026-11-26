export default function StatsPanel({ stats }) {
  return (
    <div className="stats">
      {Object.entries(stats).map(([label, value]) => (
        <div key={label}>
          <h2>{value}</h2>
          <small>{label}</small>
        </div>
      ))}
    </div>
  );
}
