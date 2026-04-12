<template>
  <div class="app-layout">
    <!-- 動態背景光暈 -->
    <div class="bg-orbs"></div>

    <!-- 側邊欄 -->
    <Sidebar
      :collapsed="sidebarCollapsed"
      :sessions="sessions"
      :current-session-id="currentSessionId"
      :backend-status="backendStatus"
      @toggle-collapse="sidebarCollapsed = !sidebarCollapsed"
      @new-chat="startNewChat"
      @select-session="loadSession"
    />

    <!-- 主要聊天區 -->
    <ChatWindow
      :messages="currentMessages"
      :is-typing="isTyping"
      :session-title="currentSessionTitle"
      @send="handleSend"
      @clear-chat="clearCurrentChat"
      @use-suggestion="handleSend"
    />

    <!-- 錯誤提示 -->
    <Transition name="toast">
      <div class="toast error-toast" v-if="errorMsg">
        ⚠️ {{ errorMsg }}
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import Sidebar from './components/Sidebar.vue'
import ChatWindow from './components/ChatWindow.vue'
import { sendMessage, clearHistory } from './api/client.js'
import axios from 'axios'

// ——— 狀態 ———
const sidebarCollapsed = ref(false)
const isTyping = ref(false)
const errorMsg = ref('')

// 後端連線狀態
const backendStatus = ref('unknown')

// Session 管理
const sessions = ref([])        // [{ id, title, messages, time }]
const currentSessionId = ref(null)

// 當前 session 的訊息
const currentMessages = computed(() => {
  const session = sessions.value.find(s => s.id === currentSessionId.value)
  return session ? session.messages : []
})

const currentSessionTitle = computed(() => {
  const session = sessions.value.find(s => s.id === currentSessionId.value)
  return session ? session.title : '新對話'
})

// ——— 初始化 ———
onMounted(async () => {
  startNewChat()
  await checkBackend()
})

async function checkBackend() {
  try {
    await axios.get('/api/../', { timeout: 3000 })
    backendStatus.value = 'online'
  } catch {
    backendStatus.value = 'offline'
  }
}

// ——— Session 操作 ———
function startNewChat() {
  const id = 'session-' + Date.now()
  sessions.value.unshift({
    id,
    title: '新對話',
    messages: [],
    time: new Date().toLocaleTimeString('zh-TW', { hour: '2-digit', minute: '2-digit' }),
  })
  currentSessionId.value = id
}

function loadSession(session) {
  currentSessionId.value = session.id
}

function clearCurrentChat() {
  const session = sessions.value.find(s => s.id === currentSessionId.value)
  if (session) {
    session.messages = []
    session.title = '新對話'
    if (session.id) clearHistory(session.id).catch(() => {})
  }
}

// ——— 發送訊息 ———
async function handleSend(text) {
  if (!text.trim() || isTyping.value) return

  const session = sessions.value.find(s => s.id === currentSessionId.value)
  if (!session) return

  // 更新 Session 標題（第一條訊息）
  if (session.messages.length === 0) {
    session.title = text.length > 25 ? text.slice(0, 25) + '…' : text
  }

  // 加入使用者訊息
  session.messages.push({
    role: 'user',
    content: text,
    timestamp: Date.now(),
  })

  isTyping.value = true
  errorMsg.value = ''

  try {
    const result = await sendMessage(text, currentSessionId.value)

    session.messages.push({
      role: 'assistant',
      content: result.answer || '（沒有收到回覆）',
      thoughtSteps: result.thought_steps || [],
      sources: result.sources || [],
      needsSearch: result.needs_search || false,
      timestamp: Date.now(),
    })

    // 如果後端分配了新的 session id，更新
    if (result.session_id && result.session_id !== currentSessionId.value) {
      session.id = result.session_id
      currentSessionId.value = result.session_id
    }

  } catch (err) {
    const msg = err.response?.data?.error || err.message || '發生未知錯誤'
    errorMsg.value = msg
    // 自動清除錯誤
    setTimeout(() => { errorMsg.value = '' }, 5000)
  } finally {
    isTyping.value = false
  }
}
</script>

<style scoped>
.app-layout {
  display: flex;
  width: 100vw;
  height: 100vh;
  overflow: hidden;
  position: relative;
}

/* Toast 錯誤提示 */
.toast {
  position: fixed;
  bottom: 100px;
  left: 50%;
  transform: translateX(-50%);
  padding: 12px 20px;
  border-radius: var(--radius-md);
  font-size: 14px;
  font-weight: 500;
  z-index: 100;
  max-width: 420px;
  text-align: center;
}

.error-toast {
  background: rgba(239, 68, 68, 0.15);
  border: 1px solid rgba(239, 68, 68, 0.4);
  color: #fca5a5;
  backdrop-filter: blur(20px);
}

/* Toast 過渡 */
.toast-enter-active, .toast-leave-active {
  transition: all 0.3s ease;
}
.toast-enter-from, .toast-leave-to {
  opacity: 0;
  transform: translateX(-50%) translateY(20px);
}
</style>
