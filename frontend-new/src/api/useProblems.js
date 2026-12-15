import { useEffect, useState } from 'react'
import { fetchProblems } from './problems'

export default function useProblems() {
  const [problems, setProblems] = useState([])
  const [isLoading, setIsLoading] = useState(true)
  const [error, setError] = useState('')
  const [retryCount, setRetryCount] = useState(0)

  useEffect(() => {
    const controller = new AbortController()

    async function loadProblems() {
      setIsLoading(true)
      setError('')
      try {
        const result = await fetchProblems({ signal: controller.signal })
        setProblems(result)
      } catch (requestError) {
        if (controller.signal.aborted) return
        setProblems([])
        setError(
          requestError.response?.data?.detail ??
            requestError.message ??
            'An unexpected error occurred.',
        )
      } finally {
        if (!controller.signal.aborted) setIsLoading(false)
      }
    }

    loadProblems()
    return () => controller.abort()
  }, [retryCount])

  return {
    problems,
    isLoading,
    error,
    retry: () => setRetryCount((count) => count + 1),
  }
}
