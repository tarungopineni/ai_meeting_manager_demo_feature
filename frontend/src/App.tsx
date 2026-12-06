import { useMemo } from 'react'
import { BrowserRouter } from 'react-router-dom'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { Toaster } from 'sonner'
import AppRoutes from './routes'
import { ClickSpark } from '@/components/ui/ClickSpark'

import { useAuthStore } from '@/store/authStore'

let nextCacheId = 0

export default function App() {
  const token = useAuthStore((state) => state.token)
  // Remount query observers with a fresh cache on sign-in, sign-out, and role changes.
  const { cacheId, queryClient } = useMemo(() => ({
    cacheId: nextCacheId++,
    queryClient: new QueryClient({
      defaultOptions: {
        queries: {
          refetchOnWindowFocus: false,
          retry: (count, error) => {
            const status = (error as { response?: { status?: number } } | null)?.response?.status
            return count < 1 && (status === undefined || status >= 500)
          },
          staleTime: 5000,
        },
      },
    }),
  }), [token])

  return (
    <BrowserRouter>
      <QueryClientProvider key={cacheId} client={queryClient}>
        <ClickSpark
          sparkColor="#6366f1"
          sparkSize={10}
          sparkRadius={20}
          sparkCount={8}
          duration={500}
        >
          <AppRoutes />
        </ClickSpark>
        <Toaster
          position="top-right"
          theme="dark"
          toastOptions={{
            style: {
              background: '#111118',
              border: '1px solid #2a2a35',
              color: '#f1f1f5',
            },
          }}
        />
      </QueryClientProvider>
    </BrowserRouter>
  )
}
