import { useState } from 'react'
import { AlertCircle, ChevronRight, Layers, Loader2, RotateCw } from 'lucide-react'
import { DIFFICULTIES, DSA_CONCEPTS, filterProblems } from '../domain/problems'

const DIFFICULTY_STYLES = {
  Easy: 'border-[#a6e3a1]/50 bg-[#a6e3a1]/10 text-[#16a34a]',
  Medium: 'border-[#f9e2af]/60 bg-[#f9e2af]/20 text-[#b45309]',
  Hard: 'border-[#f38ba8]/50 bg-[#f38ba8]/10 text-[#dc2626]',
}

export default function ProblemBrowser({
  problems,
  selected,
  onSelect,
  isLoading,
  error,
  onRetry,
  onContextChange,
  isCollapsed,
  onToggle,
}) {
  const [concept, setConcept] = useState(DSA_CONCEPTS[0])
  const [difficulty, setDifficulty] = useState(DIFFICULTIES[0])
  const matchingProblems = filterProblems(problems, concept, difficulty)
  const problemNumbers = new Map(
    problems.map((problem, index) => [problem.slug, index + 1]),
  )

  const chooseConcept = (nextConcept) => {
    if (concept !== nextConcept) {
      onContextChange()
      setConcept(nextConcept)
      setDifficulty(DIFFICULTIES[0])
    }
  }

  const chooseDifficulty = (nextDifficulty) => {
    if (difficulty !== nextDifficulty) {
      onContextChange()
      setDifficulty(nextDifficulty)
    }
  }

  if (isCollapsed) {
    return (
      <div className="flex h-full w-12 shrink-0 flex-col items-center border-r border-[#313244] bg-[#181825] max-lg:hidden">
        <button
          onClick={onToggle}
          className="mt-3 inline-flex h-8 w-8 items-center justify-center rounded-lg border border-[#313244] bg-[#1e1e2e] text-[#cdd6f4] transition-colors hover:bg-[#232334]"
          aria-label="Show problems panel"
          title="Show problems panel"
        >
          <Layers size={14} />
        </button>
        <span className="mt-3 -rotate-90 whitespace-nowrap text-[10px] font-semibold uppercase tracking-widest text-[#585b70]">
          Problems
        </span>
      </div>
    )
  }

  return (
    <aside className="flex h-full w-[300px] shrink-0 flex-col border-r border-[#313244] bg-[#181825] max-lg:h-auto max-lg:max-h-[52vh] max-lg:w-full">
      <div className="flex items-center gap-2 border-b border-[#313244] px-4 py-3">
        <Layers size={15} className="text-[#89b4fa]" />
        <span className="text-xs font-semibold tracking-widest text-[#cdd6f4] uppercase">
          Problems
        </span>
        <button
          onClick={onToggle}
          className="ml-auto inline-flex h-7 w-7 items-center justify-center rounded-md border border-[#313244] bg-[#1e1e2e] text-[#cdd6f4] transition-colors hover:bg-[#232334] max-lg:hidden"
          aria-label="Hide problems panel"
          title="Hide problems panel"
        >
          <ChevronRight size={13} className="rotate-180" />
        </button>
      </div>

      <div className="space-y-4 overflow-y-auto p-3">
        {error && (
          <div
            role="alert"
            className="rounded-lg border border-[#f38ba8]/40 bg-[#f38ba8]/10 p-3 text-xs text-[#dc2626]"
          >
            <div className="flex items-start gap-2">
              <AlertCircle size={15} className="mt-0.5 shrink-0" />
              <div className="min-w-0 flex-1">
                <p className="font-semibold">Could not load problems</p>
                <p className="mt-1 break-words">{error}</p>
                <button
                  onClick={onRetry}
                  disabled={isLoading}
                  className="mt-2 inline-flex items-center gap-1.5 rounded-md border border-[#f38ba8]/40 px-2 py-1 font-semibold hover:bg-[#f38ba8]/10 disabled:opacity-50"
                >
                  {isLoading ? (
                    <Loader2 size={12} className="animate-spin" />
                  ) : (
                    <RotateCw size={12} />
                  )}
                  Retry
                </button>
              </div>
            </div>
          </div>
        )}

        <section aria-labelledby="concept-heading">
          <div className="mb-2 flex items-center justify-between">
            <h2 id="concept-heading" className="text-[11px] font-semibold uppercase tracking-wider text-[#667085]">
              <span className="mr-1 text-[#2563eb]">1</span> Choose a concept
            </h2>
            <span className="text-[10px] text-[#98a2b3]">10 topics</span>
          </div>
          <div className="grid grid-cols-2 gap-1.5">
            {DSA_CONCEPTS.map((item) => (
              <button
                key={item}
                type="button"
                onClick={() => chooseConcept(item)}
                aria-pressed={concept === item}
                className={`min-h-9 rounded-md border px-2 py-1.5 text-left text-[11px] font-medium leading-tight transition-colors ${
                  concept === item
                    ? 'border-[#89b4fa] bg-[#89b4fa]/10 text-[#2563eb]'
                    : 'border-[#313244] bg-white text-[#667085] hover:bg-[#eef4ff]'
                }`}
              >
                {item}
              </button>
            ))}
          </div>
        </section>

        <section aria-labelledby="difficulty-heading">
          <h2 id="difficulty-heading" className="mb-2 text-[11px] font-semibold uppercase tracking-wider text-[#667085]">
            <span className="mr-1 text-[#2563eb]">2</span> Choose difficulty
          </h2>
          <div className="grid grid-cols-3 gap-1.5">
            {DIFFICULTIES.map((item) => (
              <button
                key={item}
                type="button"
                onClick={() => chooseDifficulty(item)}
                aria-pressed={difficulty === item}
                className={`rounded-md border px-2 py-2 text-xs font-semibold transition-colors ${DIFFICULTY_STYLES[item]} ${
                  difficulty === item
                    ? 'ring-2 ring-[#2563eb]/30'
                    : 'opacity-65 hover:opacity-100'
                }`}
              >
                {item}
              </button>
            ))}
          </div>
        </section>

        <section aria-labelledby="matching-heading">
          <div className="mb-2 flex items-center justify-between gap-2">
            <h2 id="matching-heading" className="min-w-0 truncate text-[11px] font-semibold uppercase tracking-wider text-[#667085]">
              <span className="mr-1 text-[#2563eb]">3</span> {concept} · {difficulty}
            </h2>
            <span className="shrink-0 rounded-full bg-[#eef4ff] px-2 py-0.5 text-[10px] font-semibold text-[#2563eb]">
              {matchingProblems.length} {matchingProblems.length === 1 ? 'problem' : 'problems'}
            </span>
          </div>

          {isLoading && problems.length === 0 ? (
            <div className="flex items-center gap-2 rounded-lg border border-[#313244] bg-white p-3 text-xs text-[#667085]">
              <Loader2 size={14} className="animate-spin text-[#2563eb]" />
              Loading problem bank…
            </div>
          ) : matchingProblems.length === 0 ? (
            <div className="rounded-lg border border-dashed border-[#d9dee7] bg-white p-3 text-xs leading-relaxed text-[#667085]">
              {problems.length === 0
                ? 'No problems are available yet. Try again when the problem service is ready.'
                : 'No problems match this concept and difficulty yet.'}
            </div>
          ) : (
            <div className="space-y-1.5">
              {matchingProblems.map((problem) => {
                const isSelected = selected?.slug === problem.slug
                return (
                  <button
                    key={problem.slug}
                    type="button"
                    onClick={() => onSelect(problem)}
                    aria-current={isSelected ? 'true' : undefined}
                    className={`w-full rounded-lg border px-3 py-2.5 text-left transition-colors ${
                      isSelected
                        ? 'border-[#89b4fa] bg-[#eef4ff] ring-1 ring-[#89b4fa]/40'
                        : 'border-[#313244] bg-white hover:bg-[#f8fafc]'
                    }`}
                  >
                    <span className="flex items-start justify-between gap-2">
                      <span className="flex min-w-0 items-start gap-1.5">
                        <span className="shrink-0 font-mono text-[10px] text-[#98a2b3]">
                          {String(problemNumbers.get(problem.slug)).padStart(2, '0')}.
                        </span>
                        <span className="text-xs font-semibold leading-snug text-[#111827]">
                          {problem.title}
                        </span>
                      </span>
                      {isSelected && <ChevronRight size={14} className="shrink-0 text-[#2563eb]" />}
                    </span>
                    <span className="mt-1.5 flex items-center gap-2">
                      <span className={`rounded-full border px-1.5 py-0.5 text-[10px] font-semibold ${DIFFICULTY_STYLES[problem.difficulty]}`}>
                        {problem.difficulty}
                      </span>
                      <span className="text-[10px] text-[#98a2b3]">{problem.concept || problem.category}</span>
                    </span>
                  </button>
                )
              })}
            </div>
          )}
        </section>
      </div>
    </aside>
  )
}
