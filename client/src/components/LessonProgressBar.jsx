export default function LessonProgressBar({ percent = 0 }) {
  const clamped = Math.min(100, Math.max(0, percent));

  return (
    <div className="h-2 w-full overflow-hidden rounded-full bg-slate-100">
      <div
        className="h-full rounded-full bg-brand-600 transition-all duration-300"
        style={{ width: `${clamped}%` }}
      />
    </div>
  );
}
