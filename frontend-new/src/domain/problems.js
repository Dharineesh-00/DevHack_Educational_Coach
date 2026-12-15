export const DSA_CONCEPTS = [
  'Arrays',
  'Strings',
  'Hashing',
  'Searching and Sorting',
  'Linked Lists',
  'Stacks',
  'Queues',
  'Trees',
  'Recursion and Backtracking',
  'Dynamic Programming',
]

export const DIFFICULTIES = ['Easy', 'Medium', 'Hard']

export function filterProblems(problems, concept, difficulty) {
  return problems.filter(
    (problem) => problem.concept === concept && problem.difficulty === difficulty,
  )
}
