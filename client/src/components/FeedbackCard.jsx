export default function FeedbackCard({ title, items, variant = 'default' }) {
  if (!items?.length) return null;

  const styles = {
    default: 'border-slate-200',
    success: 'border-emerald-200 bg-emerald-50/50',
    warning: 'border-amber-200 bg-amber-50/50',
    danger: 'border-rose-200 bg-rose-50/50',
  };

  return (
    <div className={`card border ${styles[variant]}`}>
      <h3 className="font-semibold text-slate-800">{title}</h3>
      <ul className="mt-3 space-y-2">
        {items.map((item, idx) => (
          <li key={idx} className="flex gap-2 text-sm text-slate-600">
            <span className="mt-1 text-brand-500">•</span>
            <span>{item}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
