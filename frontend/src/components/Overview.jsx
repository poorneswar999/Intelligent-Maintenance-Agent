export default function Overview({ items }) {
  const count = (test) => items.filter(test).length;
  const stats = [
    ['Total complaints', items.length],
    ['Open', count((i) => i.status === 'Open')],
    ['High priority', count((i) => i.priority === 'High')],
    ['Need inspection', count((i) => i.requires_inspection)],
  ];
  return (
    <section className="overview" aria-label="Dashboard overview">
      {stats.map(([label, value]) => (
        <div key={label}><strong>{value}</strong><span>{label}</span></div>
      ))}
    </section>
  );
}
