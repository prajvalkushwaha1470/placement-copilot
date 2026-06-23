import { getScoreBg, getScoreColor } from '../utils/auth';

export default function ResumeScoreCard({ score, summary }) {
  return (
    <div className={`card border-2 ${getScoreBg(score)}`}>
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-medium text-slate-600">Overall Resume Score</p>
          <p className={`mt-1 text-5xl font-bold ${getScoreColor(score)}`}>{score}</p>
          <p className="text-sm text-slate-500">out of 100</p>
        </div>
        <div className="flex h-24 w-24 items-center justify-center rounded-full border-4 border-white bg-white/60 text-3xl shadow-inner">
          {score >= 80 ? '🌟' : score >= 60 ? '👍' : '🔧'}
        </div>
      </div>
      {summary && (
        <p className="mt-4 rounded-xl bg-white/70 p-4 text-sm leading-relaxed text-slate-700">
          {summary}
        </p>
      )}
    </div>
  );
}
