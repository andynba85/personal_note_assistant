import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 60000,
  headers: { 'Content-Type': 'application/json' },
})

export async function sendMessage(question, sessionId) {
  const response = await api.post('/chat', {
    question,
    session_id: sessionId || undefined,
  })
  return response.data
}

export async function clearHistory(sessionId) {
  await api.delete(`/history/${sessionId}`)
}

export default api
