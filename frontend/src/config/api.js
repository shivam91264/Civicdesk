const configuredApiOrigin = import.meta.env.VITE_API_BASE_URL?.trim()

if (import.meta.env.PROD && !configuredApiOrigin) {
  throw new Error('VITE_API_BASE_URL must be set to the backend origin before building for production.')
}

export const API_ORIGIN = (configuredApiOrigin || 'http://127.0.0.1:5000').replace(/\/+$/, '')
export const API_BASE_URL = `${API_ORIGIN}/api`
