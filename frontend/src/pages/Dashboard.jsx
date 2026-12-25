import { useCallback, useEffect, useState } from 'react';
import ComplaintForm from '../components/ComplaintForm.jsx';
import HistoryTable from '../components/HistoryTable.jsx';
import Overview from '../components/Overview.jsx';
import ResultCard from '../components/ResultCard.jsx';
import { errorText, fetchComplaints } from '../services/api.js';

export default function Dashboard() {
  const [items, setItems] = useState([]);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const load = useCallback(async () => {
    setLoading(true);
    setError('');
    try {
      setItems(await fetchComplaints());
    } catch (err) {
      setError(errorText(err));
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { load(); }, [load]);

  const saved = (row) => { setResult(row); load(); };

  return (
    <>
      <header><h1>Maintenance Agent</h1><p>Equipment complaint triage</p></header>
      <main>
        <Overview items={items} />
        <div className="columns">
          <ComplaintForm onSaved={saved} />
          <ResultCard result={result} />
        </div>
        <HistoryTable items={items} loading={loading} error={error} onRefresh={load} />
      </main>
    </>
  );
}
