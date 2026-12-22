import { useEffect, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import ExerciseCard from '../components/ExerciseCard';
import LessonSidebar from '../components/LessonSidebar';
import LoadingSpinner from '../components/LoadingSpinner';
import TryItEditor from '../components/TryItEditor';
import TutorChatBox from '../components/TutorChatBox';
import { courseService } from '../services/courseService';
import { lessonService } from '../services/lessonService';

function LessonContent({ content }) {
  if (!content) return null;

  return (
    <div className="space-y-6">
      {content.intro && (
        <p className="leading-relaxed text-slate-600">{content.intro}</p>
      )}

      {content.sections?.map((section, idx) => {
        switch (section.type) {
          case 'explanation':
            return (
              <div key={idx}>
                <h3 className="font-semibold text-slate-800">{section.title}</h3>
                <p className="mt-2 leading-relaxed text-slate-600">{section.content}</p>
              </div>
            );

          case 'syntax':
            return (
              <div key={idx}>
                <h3 className="font-semibold text-slate-800">{section.title}</h3>
                <pre className="mt-2 overflow-x-auto rounded-xl bg-slate-900 p-4 text-sm text-emerald-300">
                  <code>{section.code}</code>
                </pre>
              </div>
            );

          case 'example':
            return (
              <div key={idx}>
                <h3 className="font-semibold text-slate-800">{section.title}</h3>
                <pre className="mt-2 overflow-x-auto rounded-xl bg-slate-900 p-4 text-sm text-emerald-300">
                  <code>{section.code}</code>
                </pre>
                {section.explanation && (
                  <p className="mt-2 text-sm text-slate-500">{section.explanation}</p>
                )}
              </div>
            );

          case 'key_points':
            return (
              <div key={idx}>
                <h3 className="font-semibold text-slate-800">Key Points</h3>
                <ul className="mt-2 list-disc space-y-1 pl-5 text-slate-600">
                  {section.items?.map((item, i) => (
                    <li key={i}>{item}</li>
                  ))}
                </ul>
              </div>
            );

          case 'common_mistakes':
            return (
              <div key={idx}>
                <h3 className="font-semibold text-slate-800">Common Mistakes</h3>
                <ul className="mt-2 list-disc space-y-1 pl-5 text-slate-600">
                  {section.items?.map((item, i) => (
                    <li key={i}>{item}</li>
                  ))}
                </ul>
              </div>
            );

          case 'practice':
            return (
              <div key={idx} className="rounded-xl bg-brand-50 px-4 py-3">
                <h3 className="font-semibold text-brand-800">Practice</h3>
                <p className="mt-1 text-sm text-brand-700">{section.prompt}</p>
              </div>
            );

          default:
            return null;
        }
      })}
    </div>
  );
}

export default function LessonPage() {
  const { courseSlug, lessonSlug } = useParams();

  const [lesson, setLesson] = useState(null);
  const [lessons, setLessons] = useState([]);
  const [exercises, setExercises] = useState([]);
  const [loading, setLoading] = useState(true);
  const [completing, setCompleting] = useState(false);
  const [error, setError] = useState('');

  const loadLesson = async (lessonId) => {
    const [lessonData, exerciseData] = await Promise.all([
      lessonService.getById(lessonId),
      lessonService.getExercises(lessonId),
    ]);
    setLesson(lessonData);
    setExercises(exerciseData);
  };

  useEffect(() => {
    setLoading(true);
    setError('');

    courseService
      .getLessons(courseSlug)
      .then(async (data) => {
        setLessons(data.lessons);

        const match = data.lessons.find((l) => l.slug === lessonSlug);
        if (!match) {
          setError('Lesson not found.');
          return;
        }

        await loadLesson(match.id);
      })
      .catch(() => setError('Failed to load lesson.'))
      .finally(() => setLoading(false));
  }, [courseSlug, lessonSlug]);

  const handleMarkComplete = async () => {
    if (!lesson) return;

    setCompleting(true);
    try {
      await lessonService.updateProgress(lesson.id, { status: 'completed' });

      setLesson((prev) => ({ ...prev, status: 'completed' }));
      setLessons((prev) =>
        prev.map((l) => (l.id === lesson.id ? { ...l, status: 'completed' } : l))
      );
    } catch {
      setError('Failed to update progress.');
    } finally {
      setCompleting(false);
    }
  };

  if (loading) {
    return <LoadingSpinner message="Loading lesson..." />;
  }

  if (error || !lesson) {
    return (
      <div className="rounded-xl bg-rose-50 px-4 py-3 text-sm text-rose-600">
        {error || 'Lesson not found.'}
      </div>
    );
  }

  const lessonRecommendations = [
    ...(lesson?.status !== 'completed'
      ? [
          {
            title: 'Finish this lesson',
            description:
              'Mark it complete after reading the content and attempting exercises.',
          },
        ]
      : []),
    {
      title: 'Ask the AI tutor for a revision',
      description: 'Try: "Summarize this lesson and test me with 5 MCQs."',
    },
    {
      title: 'Ask for interview prep',
      description: 'Try: "How can this topic be asked in interviews?"',
    },
  ];

  return (
    <div className="space-y-6">
      <div>
        <Link
          to={`/learn-hub/${courseSlug}`}
          className="text-sm text-brand-600 hover:underline"
        >
          ← Back to {lesson.course_title}
        </Link>

        <div className="mt-3 flex flex-wrap items-start justify-between gap-4">
          <div>
            <h1 className="text-2xl font-bold text-slate-900">{lesson.title}</h1>
            <p className="mt-1 text-slate-500">{lesson.summary}</p>
          </div>

          {lesson.status !== 'completed' ? (
            <button
              type="button"
              onClick={handleMarkComplete}
              disabled={completing}
              className="btn-primary text-sm"
            >
              {completing ? 'Saving...' : 'Mark Complete'}
            </button>
          ) : (
            <span className="rounded-full bg-emerald-50 px-3 py-1 text-sm font-medium text-emerald-700">
              Completed
            </span>
          )}
        </div>
      </div>

      <div className="grid gap-6 lg:grid-cols-4">
        {/* Sidebar */}
        <div className="lg:col-span-1">
          <LessonSidebar lessons={lessons} currentLessonId={lesson.id} />
        </div>

        {/* Main Content */}
        <div className="space-y-6 lg:col-span-3">
          {/* Lesson Content */}
          <div className="card">
            <LessonContent content={lesson.content} />
          </div>

          {/* Try it editor */}
          <TryItEditor starterCode={lesson.starter_code || '<p>Hello!</p>'} />

          {/* Exercises */}
          {exercises.length > 0 && (
            <div className="space-y-4">
              <h2 className="text-lg font-semibold text-slate-800">Exercises</h2>
              {exercises.map((exercise) => (
                <ExerciseCard
                  key={exercise.id}
                  exercise={exercise}
                  lessonId={lesson.id}
                />
              ))}
            </div>
          )}

          {/* Recommendations */}
          <div className="card">
            <h2 className="text-lg font-semibold text-slate-800">What should I do next?</h2>
            <div className="mt-4 grid gap-3 sm:grid-cols-2">
              {lessonRecommendations.map((item) => (
                <div key={item.title} className="rounded-xl border border-slate-100 p-4">
                  <p className="font-medium text-slate-800">{item.title}</p>
                  <p className="mt-1 text-sm text-slate-500">{item.description}</p>
                </div>
              ))}
            </div>
          </div>

          {/* AI Tutor */}
          <TutorChatBox courseId={lesson.course_id} lessonId={lesson.id} />
        </div>
      </div>
    </div>
  );
}