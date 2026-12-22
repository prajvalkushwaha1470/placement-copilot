import { useState } from 'react';
import { lessonService } from '../services/lessonService';

export default function ExerciseCard({ exercise, lessonId, onComplete }) {
  const [answer, setAnswer] = useState('');
  const [selected, setSelected] = useState(null);
  const [result, setResult] = useState(null);
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    try {
      let submittedAnswer = answer;
      if (exercise.exercise_type === 'mcq') {
        submittedAnswer = selected;
      }
      const data = await lessonService.submitExercise(lessonId, exercise.id, submittedAnswer);
      setResult(data);
      if (data.is_correct && onComplete) onComplete();
    } catch {
      setResult({ is_correct: false, explanation: 'Failed to submit answer.' });
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="card space-y-3">
      <div className="flex items-center justify-between">
        <span className="rounded-full bg-slate-100 px-2.5 py-0.5 text-xs font-medium uppercase text-slate-600">
          {exercise.exercise_type.replace('_', ' ')}
        </span>
        <span className="text-xs text-slate-400">{exercise.difficulty}</span>
      </div>

      <p className="text-sm font-medium text-slate-800">{exercise.prompt}</p>

      <form onSubmit={handleSubmit} className="space-y-3">
        {exercise.exercise_type === 'mcq' && exercise.choices && (
          <div className="space-y-2">
            {exercise.choices.map((choice, idx) => (
              <label
                key={idx}
                className={`flex cursor-pointer items-center gap-2 rounded-xl border px-3 py-2 text-sm transition ${
                  selected === idx
                    ? 'border-brand-300 bg-brand-50'
                    : 'border-slate-200 hover:border-slate-300'
                }`}
              >
                <input
                  type="radio"
                  name={`exercise-${exercise.id}`}
                  checked={selected === idx}
                  onChange={() => setSelected(idx)}
                />
                {choice}
              </label>
            ))}
          </div>
        )}

        {(exercise.exercise_type === 'code' || exercise.exercise_type === 'short_answer') && (
          <input
            type="text"
            value={answer}
            onChange={(e) => setAnswer(e.target.value)}
            className="input-field text-sm"
            placeholder="Your answer..."
          />
        )}

        <button
          type="submit"
          className="btn-primary text-sm"
          disabled={submitting || (exercise.exercise_type === 'mcq' && selected === null)}
        >
          {submitting ? 'Checking...' : 'Submit Answer'}
        </button>
      </form>

      {result && (
        <div
          className={`rounded-xl px-3 py-2 text-sm ${
            result.is_correct ? 'bg-emerald-50 text-emerald-700' : 'bg-rose-50 text-rose-700'
          }`}
        >
          {result.is_correct ? 'Correct!' : 'Not quite.'}
          {result.explanation && <p className="mt-1">{result.explanation}</p>}
          {!result.is_correct && result.correct_answer != null && (
            <p className="mt-1 text-xs opacity-80">Expected: {String(result.correct_answer)}</p>
          )}
        </div>
      )}
    </div>
  );
}
