export default function InterviewAnswerBox({ value, onChange, onSubmit, loading, disabled }) {
  return (
    <div className="card">
      <label htmlFor="answer" className="label-text">
        Your Answer
      </label>
      <textarea
        id="answer"
        rows={6}
        className="input-field resize-none"
        placeholder="Type your answer here. Be clear and structured..."
        value={value}
        onChange={(e) => onChange(e.target.value)}
        disabled={disabled}
      />
      <div className="mt-4 flex justify-end">
        <button
          type="button"
          className="btn-primary"
          onClick={onSubmit}
          disabled={loading || !value.trim() || disabled}
        >
          {loading ? 'Evaluating...' : 'Submit Answer'}
        </button>
      </div>
    </div>
  );
}
