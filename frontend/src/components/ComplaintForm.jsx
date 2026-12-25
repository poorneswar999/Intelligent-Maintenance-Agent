import { useState } from 'react';
import { createComplaint, errorText } from '../services/api.js';

export default function ComplaintForm({ onSaved }) {
  const [text, setText] = useState('');
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState(null);

  async function submit(event) {
    event.preventDefault();
    if (text.trim().length < 5) {
      setMessage({ type: 'error', text: 'Describe the problem in at least 5 characters.' });
      return;
    }
    setBusy(true);
    setMessage(null);
    try {
      const saved = await createComplaint(text.trim());
      onSaved(saved);
      setText('');
      setMessage({ type: 'success', text: `Complaint #${saved.id} classified and saved.` });
    } catch (err) {
      setMessage({ type: 'error', text: errorText(err) });
    } finally {
      setBusy(false);
    }
  }

  return (
    <form className="panel" onSubmit={submit}>
      <h2>New complaint</h2>
      <label htmlFor="complaint">What is wrong, and with which equipment?</label>
      <textarea id="complaint" rows="5" maxLength="2000" value={text} disabled={busy}
        placeholder="The motor is overheating and producing a burning smell."
        onChange={(e) => setText(e.target.value)} />
      <div className="actions">
        <button type="submit" disabled={busy}>{busy ? 'Submitting…' : 'Submit'}</button>
        <button type="button" className="secondary" disabled={busy}
          onClick={() => { setText(''); setMessage(null); }}>Clear</button>
        {busy && <span className="spinner" role="status" aria-label="Classifying" />}
      </div>
      {message && <p className={`message ${message.type}`} role="alert">{message.text}</p>}
    </form>
  );
}
