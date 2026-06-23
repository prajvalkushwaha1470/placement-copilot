import { useState } from 'react';
import EmptyState from '../components/EmptyState';
import InterviewAnswerBox from '../components/InterviewAnswerBox';
import InterviewQuestionCard from '../components/InterviewQuestionCard';
import LoadingSpinner from '../components/LoadingSpinner';
import ResumeScoreCard from '../components/ResumeScoreCard';
import { interviewService } from '../services/interviewService';

const INITIAL_SETUP = {
  interview_type: 'Mixed',
  difficulty: 'Medium',
  target_role: '',
  target_company: '',
  total_questions: 5,
};

export default function MockInterviewPage() {
  const [setup, setSetup] = useState(INITIAL_SETUP);
  const [session, setSession] = useState(null);
  const [questionIndex, setQuestionIndex] = useState(0);
  const [currentQuestion, setCurrentQuestion] = useState('');
  const [answer, setAnswer] = useState('');
  const [feedback, setFeedback] = useState(null);
  const [pendingNext, setPendingNext] = useState(null);
  const [completed, setCompleted] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleStart = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    setFeedback(null);
    setPendingNext(null);
    setCompleted(false);
    try {
      const data = await interviewService.start(setup);
      setSession(data);
      setQuestionIndex(data.current_question_index);
      setCurrentQuestion(data.question);
      setAnswer('');
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to start interview.');
    } finally {
      setLoading(false);
    }
  };

  const handleSubmitAnswer = async () => {
    if (!session || !answer.trim()) return;
    setError('');
    setLoading(true);
    try {
      const result = await interviewService.submitAnswer(session.id, answer);
      setFeedback(result);

      if (result.is_complete) {
        setCompleted(true);
        setCurrentQuestion('');
        setPendingNext(null);
      } else {
        setPendingNext(result.next_question);
      }
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to submit answer.');
    } finally {
      setLoading(false);
    }
  };

  const goToNextQuestion = () => {
    setQuestionIndex((prev) => prev + 1);
    setCurrentQuestion(pendingNext);
    setAnswer('');
    setFeedback(null);
    setPendingNext(null);
  };

  const resetSession = () => {
    setSession(null);
    setQuestionIndex(0);
    setCurrentQuestion('');
    setAnswer('');
    setFeedback(null);
    setPendingNext(null);
    setCompleted(false);
    setError('');
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold text-slate-900">Mock Interview</h1>
        <p className="mt-2 text-slate-500">
          Practice with AI-generated questions and get instant feedback on your answers.
        </p>
      </div>

      {!session && (
        <form onSubmit={handleStart} className="card max-w-2xl space-y-4">
          <div className="grid gap-4 sm:grid-cols-2">
            <Field label="Interview Type">
              <select
                className="input-field"
                value={setup.interview_type}
                onChange={(e) => setSetup({ ...setup, interview_type: e.target.value })}
              >
                <option value="HR">HR</option>
                <option value="Technical">Technical</option>
                <option value="Mixed">Mixed</option>
              </select>
            </Field>
            <Field label="Difficulty">
              <select
                className="input-field"
                value={setup.difficulty}
                onChange={(e) => setSetup({ ...setup, difficulty: e.target.value })}
              >
                <option value="Easy">Easy</option>
                <option value="Medium">Medium</option>
                <option value="Hard">Hard</option>
              </select>
            </Field>
          </div>

          <Field label="Target Role">
            <input
              required
              className="input-field"
              placeholder="e.g. SDE Intern, Backend Engineer"
              value={setup.target_role}
              onChange={(e) => setSetup({ ...setup, target_role: e.target.value })}
            />
          </Field>

          <Field label="Target Company (optional)">
            <input
              className="input-field"
              placeholder="e.g. Google, Amazon"
              value={setup.target_company}
              onChange={(e) => setSetup({ ...setup, target_company: e.target.value })}
            />
          </Field>

          <Field label="Number of Questions">
            <input
              type="number"
              min={3}
              max={10}
              className="input-field"
              value={setup.total_questions}
              onChange={(e) => setSetup({ ...setup, total_questions: Number(e.target.value) })}
            />
          </Field>

          {error && (
            <p className="rounded-xl bg-rose-50 px-4 py-3 text-sm text-rose-600">{error}</p>
          )}

          <button type="submit" className="btn-primary" disabled={loading}>
            {loading ? 'Starting...' : 'Start Interview'}
          </button>
        </form>
      )}

      {session && !completed && (
        <div className="mx-auto max-w-3xl space-y-6">
          <div className="flex items-center justify-between">
            <p className="text-sm text-slate-500">
              {setup.interview_type} • {setup.difficulty} • {setup.target_role}
            </p>
            <button type="button" className="btn-secondary text-sm" onClick={resetSession}>
              End Session
            </button>
          </div>

          <InterviewQuestionCard
            question={currentQuestion}
            index={questionIndex}
            total={session.total_questions}
          />

          <InterviewAnswerBox
            value={answer}
            onChange={setAnswer}
            onSubmit={handleSubmitAnswer}
            loading={loading}
            disabled={Boolean(feedback) || Boolean(pendingNext)}
          />

          {feedback && (
            <div className="card border-l-4 border-l-emerald-500">
              <div className="flex items-center justify-between">
                <h3 className="font-semibold text-slate-800">Answer Feedback</h3>
                <span className="rounded-full bg-emerald-100 px-3 py-1 text-sm font-bold text-emerald-700">
                  {feedback.score}/100
                </span>
              </div>
              <p className="mt-3 text-sm leading-relaxed text-slate-600">{feedback.feedback}</p>
              <div className="mt-4 grid grid-cols-2 gap-2 text-xs sm:grid-cols-5">
                {[
                  ['Clarity', feedback.clarity],
                  ['Correctness', feedback.correctness],
                  ['Confidence', feedback.confidence],
                  ['Tech Depth', feedback.technical_depth],
                  ['Communication', feedback.communication],
                ].map(([label, val]) => (
                  <div key={label} className="rounded-lg bg-slate-50 p-2 text-center">
                    <p className="text-slate-500">{label}</p>
                    <p className="font-bold text-slate-800">{val}/5</p>
                  </div>
                ))}
              </div>
              {pendingNext && (
                <div className="mt-4 flex justify-end">
                  <button type="button" className="btn-primary" onClick={goToNextQuestion}>
                    Next Question →
                  </button>
                </div>
              )}
            </div>
          )}

          {loading && <LoadingSpinner message="Evaluating your answer..." />}
          {error && (
            <p className="rounded-xl bg-rose-50 px-4 py-3 text-sm text-rose-600">{error}</p>
          )}
        </div>
      )}

      {completed && feedback && (
        <div className="mx-auto max-w-3xl space-y-6">
          <ResumeScoreCard
            score={feedback.overall_score}
            summary={feedback.overall_feedback}
          />
          <button type="button" className="btn-primary" onClick={resetSession}>
            Start New Interview
          </button>
        </div>
      )}

      {!session && !loading && (
        <EmptyState
          title="Ready to practice?"
          description="Configure your interview settings above and start your mock session."
        />
      )}
    </div>
  );
}

function Field({ label, children }) {
  return (
    <div>
      <label className="label-text">{label}</label>
      {children}
    </div>
  );
}
