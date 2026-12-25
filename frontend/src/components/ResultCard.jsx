import Badge from './Badge.jsx';

export default function ResultCard({ result }) {
  return (
    <section className="panel" aria-live="polite">
      <h2>Classification result</h2>
      {!result ? (
        <p className="muted">Submit a complaint to see its category and priority here.</p>
      ) : (
        <>
          {result.requires_inspection && (
            <div className="hazard"><p>High risk: a person must inspect this equipment.</p></div>
          )}
          <p>{result.complaint}</p>
          <dl>
            <dt>Category</dt><dd>{result.category}</dd>
            <dt>Priority</dt><dd><Badge value={result.priority} /></dd>
            <dt>Status</dt><dd>{result.status}</dd>
          </dl>
          <p className="muted">{result.explanation}</p>
        </>
      )}
    </section>
  );
}
