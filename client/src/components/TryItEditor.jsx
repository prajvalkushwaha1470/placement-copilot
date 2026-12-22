import { useEffect, useState } from 'react';

export default function TryItEditor({ starterCode = '' }) {
  const [code, setCode] = useState(starterCode);
  const [preview, setPreview] = useState(starterCode);

  useEffect(() => {
    setCode(starterCode);
    setPreview(starterCode);
  }, [starterCode]);

  const handleRun = () => {
    setPreview(code);
  };

  const handleReset = () => {
    setCode(starterCode);
    setPreview(starterCode);
  };

  return (
    <div className="card space-y-3">
      <div className="flex items-center justify-between">
        <h3 className="font-semibold text-slate-800">Try it Yourself</h3>
        <div className="flex gap-2">
          <button type="button" onClick={handleReset} className="btn-secondary text-xs px-3 py-1.5">
            Reset
          </button>
          <button type="button" onClick={handleRun} className="btn-primary text-xs px-3 py-1.5">
            Run
          </button>
        </div>
      </div>

      <textarea
        value={code}
        onChange={(e) => setCode(e.target.value)}
        className="input-field h-40 font-mono text-sm"
        spellCheck={false}
      />

      <div>
        <p className="mb-2 text-xs font-medium text-slate-500">Preview</p>
        <iframe
          title="HTML Preview"
          srcDoc={preview}
          sandbox="allow-scripts"
          className="h-48 w-full rounded-xl border border-slate-200 bg-white"
        />
      </div>
    </div>
  );
}
