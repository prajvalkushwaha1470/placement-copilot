import { useRef } from 'react';

export default function FileUpload({ file, onFileChange, accept = '.pdf' }) {
  const inputRef = useRef(null);

  return (
    <div
      className="cursor-pointer rounded-2xl border-2 border-dashed border-slate-300 bg-slate-50 p-8 text-center transition hover:border-brand-400 hover:bg-brand-50/30"
      onClick={() => inputRef.current?.click()}
      onKeyDown={(e) => e.key === 'Enter' && inputRef.current?.click()}
      role="button"
      tabIndex={0}
    >
      <input
        ref={inputRef}
        type="file"
        accept={accept}
        className="hidden"
        onChange={(e) => onFileChange(e.target.files?.[0] || null)}
      />
      <div className="text-4xl">📎</div>
      <p className="mt-3 font-medium text-slate-800">
        {file ? file.name : 'Click to upload your resume PDF'}
      </p>
      <p className="mt-1 text-sm text-slate-500">PDF only, max 5MB</p>
    </div>
  );
}
