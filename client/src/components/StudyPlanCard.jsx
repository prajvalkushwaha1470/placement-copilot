export default function StudyPlanCard({ week }) {
  return (
    <div className="card relative overflow-hidden">
      <div className="absolute left-0 top-0 h-full w-1 bg-brand-500" />
      <div className="pl-4">
        <div className="flex items-center gap-3">
          <span className="flex h-10 w-10 items-center justify-center rounded-full bg-brand-100 text-sm font-bold text-brand-700">
            W{week.week}
          </span>
          <div>
            <h3 className="font-semibold text-slate-800">Week {week.week}</h3>
            <p className="text-sm text-brand-600">{week.focus}</p>
          </div>
        </div>

        <div className="mt-4 grid gap-4 md:grid-cols-2">
          <Section title="Daily Tasks" items={week.tasks} />
          <Section title="Coding Goals" items={week.coding_goals} />
          <Section title="Aptitude Goals" items={week.aptitude_goals} />
          <Section title="Interview Goals" items={week.interview_goals} />
        </div>
      </div>
    </div>
  );
}

function Section({ title, items }) {
  if (!items?.length) return null;
  return (
    <div>
      <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">{title}</p>
      <ul className="mt-2 space-y-1">
        {items.map((item, i) => (
          <li key={i} className="text-sm text-slate-600">
            • {item}
          </li>
        ))}
      </ul>
    </div>
  );
}
