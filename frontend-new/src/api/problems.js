import apiClient from './client'
import { DIFFICULTIES, DSA_CONCEPTS } from '../domain/problems'

function isOptionalString(value) {
  return value === undefined || value === null || typeof value === 'string'
}

function isOptionalStringList(value) {
  return (
    value === undefined ||
    value === null ||
    typeof value === 'string' ||
    (Array.isArray(value) && value.every((item) => typeof item === 'string'))
  )
}

function isProblem(problem) {
  return (
    problem !== null &&
    typeof problem === 'object' &&
    (typeof problem.id === 'number' || typeof problem.id === 'string') &&
    typeof problem.slug === 'string' &&
    problem.slug.trim().length > 0 &&
    typeof problem.title === 'string' &&
    problem.title.trim().length > 0 &&
    DSA_CONCEPTS.includes(problem.concept) &&
    DIFFICULTIES.includes(problem.difficulty) &&
    typeof problem.description === 'string' &&
    problem.description.trim().length > 0 &&
    typeof problem.starter_code === 'string' &&
    isOptionalString(problem.input_format) &&
    isOptionalString(problem.output_format) &&
    (problem.examples === undefined ||
      problem.examples === null ||
      (Array.isArray(problem.examples) &&
        problem.examples.every(
          (example) =>
            example &&
            typeof example.input === 'string' &&
            typeof example.output === 'string' &&
            (example.explanation === undefined ||
              typeof example.explanation === 'string'),
        ))) &&
    isOptionalStringList(problem.constraints) &&
    isOptionalStringList(problem.hints)
  )
}

export async function fetchProblems({ signal } = {}) {
  const response = await apiClient.get('/problems', { signal })
  const problems = response.data?.problems

  if (!Array.isArray(problems) || !problems.every(isProblem)) {
    throw new Error('The problems API returned an invalid response.')
  }

  const slugs = problems.map((problem) => problem.slug)
  if (new Set(slugs).size !== slugs.length) {
    throw new Error('The problems API returned duplicate problem slugs.')
  }
  const ids = problems.map((problem) => String(problem.id))
  if (new Set(ids).size !== ids.length) {
    throw new Error('The problems API returned duplicate problem IDs.')
  }

  return problems
}
