import { useState } from 'react';
import Badge from './Badge.jsx';

export default function HistoryTable({ items, loading, error, onRefresh }) {
  const [openId, setOpenId] = useState(null);
  const toggle = (id) => setOpenId((current) => (current === id ? null : id));

  return (
    <section className="panel">
      <div className="heading">
        <h2>Complaint history</h2>
        <button className="secondary" onClick={onRefresh} disabled={loading}>Refresh</button>
      </div>
      {loading && <p className="muted" role="status">Loading history…</p>}
      {error && <p className="message error" role="alert">{error}</p>}
      {!loading && !error && items.length === 0 && (
        <p className="muted">No complaints yet. Submit one above.</p>
      )}
      {items.length > 0 && (
        <div className="scroll">
          <table>
            <thead>
              <tr>{['ID', 'Date and time', 'Complaint', 'Category', 'Priority', 'Status']
                .map((h) => <th key={h}>{h}</th>)}</tr>
            </thead>
              {items.map((i) => (
                <tbody key={i.id} className="record" onClick={() => toggle(i.id)}>
                <tr className={`${i.requires_inspection ? 'risk' : ''} ${openId === i.id ? 'open' : ''}`}>
                  <td>{i.id}</td>
                  <td>{new Date(i.created_at).toLocaleString()}</td>
                  <td>
                    <button type="button" className="row-toggle" aria-expanded={openId === i.id}>
                      {i.complaint}
                    </button>
                    {i.requires_inspection && <small>Inspection required</small>}
                  </td>
                  <td>{i.category}</td>
                  <td><Badge value={i.priority} /></td>
                  <td>{i.status}</td>
                </tr>
                {openId === i.id && (
                  <tr className={`detail ${i.requires_inspection ? 'risk' : ''}`}>
                    <td />
                    <td colSpan="5"><b>Description:</b> {i.explanation || 'No description saved.'}</td>
                  </tr>
                )}
                </tbody>
              ))}
          </table>
        </div>
      )}
    </section>
  );
}