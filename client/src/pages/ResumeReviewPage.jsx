import { useEffect, useState } from 'react';
import EmptyState from '../components/EmptyState';
import FeedbackCard from '../components/FeedbackCard';
import FileUpload from '../components/FileUpload';
import LoadingSpinner from '../components/LoadingSpinner';
import ResumeScoreCard from '../components/ResumeScoreCard';
import { resumeService } from '../services/resumeService';
import { formatDate } from '../utils/auth';

export default function ResumeReviewPage() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    resumeService.getHistory().then(setHistory).catch(() => {});
  }, [result]);

  const handleAnalyze = async () => {
    if (!file) return;
    setError('');
    setLoading(true);
    try {
      const data = await resumeService.analyze(file);
      setResult(data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to analyze resume.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold text-slate-900">Resume Review</h1>
        <p className="mt-2 text-slate-500">
          Upload your resume PDF for AI-powered ATS scoring and improvement suggestions.
        </p>
      </div>

      <div className="grid gap-8 lg:grid-cols-2">
        <div className="space-y-4">
          <FileUpload file={file} onFileChange={setFile} />
          <button
            type="button"
            className="btn-primary w-full"
            onClick={handleAnalyze}
            disabled={!file || loading}
          >
            {loading ? 'Analyzing...' : 'Analyze Resume'}
          </button>
          {error && (
            <p className="rounded-xl bg-rose-50 px-4 py-3 text-sm text-rose-600">{error}</p>
          )}
        </div>

        <div className="card">
          <h2 className="font-semibold text-slate-800">Analysis History</h2>
          {history.length === 0 ? (
            <p className="mt-4 text-sm text-slate-500">No previous analyses.</p>
          ) : (
            <ul className="mt-4 divide-y divide-slate-100">
              {history.map((item) => (
                <li key={item.id} className="flex items-center justify-between py-3">
                  <div>
                    <p className="font-medium text-slate-800">{item.file_name}</p>
                    <p className="text-sm text-slate-500">Score: {item.score}/100</p>
                  </div>
                  <span className="text-xs text-slate-400">{formatDate(item.created_at)}</span>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>

      {loading && <LoadingSpinner message="AI is analyzing your resume..." />}

      {result && !loading && (
        <div className="space-y-6">
          <ResumeScoreCard score={result.score} summary={result.summary} />
          <div className="grid gap-4 md:grid-cols-2">
            <FeedbackCard title="Strengths" items={result.strengths} variant="success" />
            <FeedbackCard title="Weaknesses" items={result.weaknesses} variant="warning" />
            <FeedbackCard title="Missing Skills" items={result.missing_skills} variant="danger" />
            <FeedbackCard title="ATS Improvements" items={result.ats_issues} />
            <FeedbackCard title="Project Feedback" items={result.project_feedback} />
          </div>
        </div>
      )}

      {!result && !loading && (
        <EmptyState
          title="No analysis yet"
          description="Upload a PDF resume and click Analyze to get AI feedback."
        />
      )}
    </div>
  );
}
