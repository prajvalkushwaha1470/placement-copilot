import { useEffect, useRef, useState } from 'react';
import { learningService } from '../services/learningService';

const DEFAULT_PROMPTS = [
  'Explain this lesson in simple words',
  'Give me one real-world example',
  'What are the key points I should remember?',
  'Test me with 5 MCQs',
  'Ask interview questions from this lesson',
];

export default function TutorChatBox({ courseId, lessonId }) {
  const [session, setSession] = useState(null);
  const [input, setInput] = useState('');
  const [language, setLanguage] = useState('english');
  const [mode, setMode] = useState('beginner');
  const [loading, setLoading] = useState(false);
  const [startingSession, setStartingSession] = useState(true);
  const [error, setError] = useState('');
  const messagesEndRef = useRef(null);

  useEffect(() => {
    let cancelled = false;

    const initSession = async () => {
      setStartingSession(true);
      setError('');
      setSession(null); // old session flash avoid

      try {
        const data = await learningService.createSession({
          course_id: courseId,
          lesson_id: lessonId,
          language,
          mode,
        });

        if (!cancelled) {
          setSession(data);
        }
      } catch (err) {
        if (!cancelled) {
          setError('Could not start tutor session.');
        }
      } finally {
        if (!cancelled) {
          setStartingSession(false);
        }
      }
    };

    if (courseId && lessonId) {
      initSession();
    }

    return () => {
      cancelled = true;
    };
  }, [courseId, lessonId, language, mode]);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [session?.messages, loading]);

  const sendMessage = async (text) => {
    if (!text.trim() || !session || loading) return;

    setError('');
    setLoading(true);
    setInput('');

    try {
      const updated = await learningService.sendMessage(session.id, text.trim());
      setSession(updated);
    } catch (err) {
      setError('Failed to get tutor response.');
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    sendMessage(input);
  };

  const quickPrompts =
    session?.starter_prompts?.length > 0 ? session.starter_prompts : DEFAULT_PROMPTS;

  return (
    <div className="card flex h-[620px] flex-col rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
      {/* Header */}
      <div className="mb-4 flex items-start justify-between gap-3 border-b border-slate-100 pb-3">
        <div>
          <h3 className="text-lg font-semibold text-slate-800">AI Tutor</h3>
          {session?.lesson_title ? (
            <p className="mt-1 text-xs text-slate-500">
              {session.course_title} • {session.lesson_title}
            </p>
          ) : (
            <p className="mt-1 text-xs text-slate-500">
              Ask doubts, get explanations, examples, MCQs, and interview questions.
            </p>
          )}
        </div>

        <div className="flex gap-2">
          <select
            value={language}
            onChange={(e) => setLanguage(e.target.value)}
            className="rounded-lg border border-slate-200 bg-white px-3 py-2 text-xs text-slate-700 outline-none"
          >
            <option value="english">English</option>
            <option value="hindi">Hindi</option>
            <option value="hinglish">Hinglish</option>
          </select>

          <select
            value={mode}
            onChange={(e) => setMode(e.target.value)}
            className="rounded-lg border border-slate-200 bg-white px-3 py-2 text-xs text-slate-700 outline-none"
          >
            <option value="beginner">Beginner</option>
            <option value="detailed">Detailed</option>
            <option value="interview">Interview</option>
            <option value="revision">Revision</option>
          </select>
        </div>
      </div>

      {/* Chat area */}
      <div className="flex-1 overflow-y-auto rounded-2xl border border-slate-100 bg-slate-50 p-4">
        {startingSession ? (
          <div className="flex h-full items-center justify-center">
            <p className="text-sm text-slate-400">Starting tutor session...</p>
          </div>
        ) : !session?.messages || session.messages.length === 0 ? (
          <div className="rounded-2xl border border-dashed border-slate-200 bg-white p-4 text-sm text-slate-600">
            <p className="font-medium text-slate-800">What can this tutor do?</p>
            <ul className="mt-2 list-disc space-y-1 pl-5 text-sm text-slate-600">
              <li>Explain the lesson in simple words</li>
              <li>Give real-world examples</li>
              <li>Generate interview questions</li>
              <li>Test you with MCQs</li>
              <li>Revise key points quickly</li>
            </ul>
          </div>
        ) : (
          <div className="space-y-4">
            {session.messages.map((msg) => {
              const isUser = msg.role === 'user';

              return (
                <div
                  key={msg.id}
                  className={`flex ${isUser ? 'justify-end' : 'justify-start'}`}
                >
                  <div className={`max-w-[85%] ${isUser ? 'items-end' : 'items-start'} flex flex-col`}>
                    <span className="mb-1 text-[11px] font-medium uppercase tracking-wide text-slate-400">
                      {isUser ? 'You' : 'Tutor'}
                    </span>

                    <div
                      className={`rounded-2xl px-4 py-3 text-sm leading-6 whitespace-pre-line shadow-sm ${
                        isUser
                          ? 'bg-brand-600 text-white'
                          : 'border border-slate-200 bg-white text-slate-700'
                      }`}
                    >
                      {msg.content}
                    </div>
                  </div>
                </div>
              );
            })}

            {loading && (
              <div className="flex justify-start">
                <div className="max-w-[85%]">
                  <span className="mb-1 block text-[11px] font-medium uppercase tracking-wide text-slate-400">
                    Tutor
                  </span>
                  <div className="rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm text-slate-500 shadow-sm">
                    Thinking...
                  </div>
                </div>
              </div>
            )}
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Quick prompts */}
      <div className="mt-4">
        <p className="mb-2 text-xs font-medium uppercase tracking-wide text-slate-400">
          Quick prompts
        </p>
        <div className="flex flex-wrap gap-2">
          {quickPrompts.map((prompt) => (
            <button
              key={prompt}
              type="button"
              onClick={() => sendMessage(prompt)}
              disabled={loading || !session}
              className="rounded-full border border-slate-200 bg-white px-3 py-1.5 text-xs text-slate-700 transition hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {prompt}
            </button>
          ))}
        </div>
      </div>

      {/* Error */}
      {error && (
        <p className="mt-3 rounded-lg bg-rose-50 px-3 py-2 text-xs text-rose-600">
          {error}
        </p>
      )}

      {/* Input */}
      <form onSubmit={handleSubmit} className="mt-4 flex gap-2">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask the tutor anything from this lesson..."
          className="input-field flex-1 text-sm"
          disabled={loading || !session}
        />
        <button
          type="submit"
          className="btn-primary px-5 text-sm"
          disabled={loading || !session || !input.trim()}
        >
          Send
        </button>
      </form>
    </div>
  );
}