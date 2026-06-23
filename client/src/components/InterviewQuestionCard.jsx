export default function InterviewQuestionCard({ question, index, total }) {
  return (
    <div className="card border-l-4 border-l-brand-500">
      <p className="text-xs font-semibold uppercase tracking-wide text-brand-600">
        Question {index + 1} of {total}
      </p>
      <p className="mt-3 text-lg font-medium leading-relaxed text-slate-800">{question}</p>
    </div>
  );
}
