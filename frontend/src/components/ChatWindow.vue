<template>
  <div class="chat-window">
    <!-- 頂部 Header -->
    <div class="chat-header">
      <div class="header-left">
        <div class="header-title">{{ sessionTitle }}</div>
        <div class="header-subtitle" v-if="messages.length > 0">
          {{ messages.length }} 則訊息
        </div>
      </div>
      <div class="header-actions">
        <button class="btn btn-ghost" @click="$emit('clear-chat')" title="清除對話">
          🗑 清除
        </button>
      </div>
    </div>

    <!-- 訊息區域 -->
    <div class="messages-area" ref="messagesRef">
      <!-- 歡迎畫面 -->
      <div class="welcome" v-if="messages.length === 0 && !isTyping">
        <div class="welcome-icon">✦</div>
        <h1 class="welcome-title">你好，我是你的 AI 助理</h1>
        <p class="welcome-sub">我可以搜尋網路、整理資訊、回答後續問題</p>
        <div class="suggestions">
          <button
            v-for="s in suggestions"
            :key="s"
            class="suggestion-chip"
            @click="$emit('use-suggestion', s)"
          >{{ s }}</button>
        </div>
      </div>

      <!-- 訊息列表 -->
      <div class="messages-list" v-if="messages.length > 0 || isTyping">
        <MessageBubble
          v-for="(msg, i) in messages"
          :key="i"
          :role="msg.role"
          :content="msg.content"
          :thought-steps="msg.thoughtSteps || []"
          :sources="msg.sources || []"
          :needs-search="msg.needsSearch || false"
          :timestamp="msg.timestamp"
        />
        <!-- 打字中動畫 -->
        <MessageBubble
          v-if="isTyping"
          role="assistant"
          :is-typing="true"
          :timestamp="Date.now()"
        />
      </div>
    </div>

    <!-- 輸入區 -->
    <InputBar :disabled="isTyping" @send="$emit('send', $event)" />
  </div>
</template>

<script setup>
import { ref, watch, nextTick } from 'vue'
import MessageBubble from './MessageBubble.vue'
import InputBar from './InputBar.vue'

const props = defineProps({
  messages: { type: Array, default: () => [] },
  isTyping: { type: Boolean, default: false },
  sessionTitle: { type: String, default: '新對話' },
})

defineEmits(['send', 'clear-chat', 'use-suggestion'])

const messagesRef = ref(null)

const suggestions = [
  '台灣今天 AI 新聞有哪些？',
  '解釋什麼是 LangGraph',
  'Python 最新版本有什麼新功能？',
  '推薦幾本 2024 年值得讀的書',
]

function scrollToBottom() {
  nextTick(() => {
    const el = messagesRef.value
    if (el) el.scrollTop = el.scrollHeight
  })
}

watch(() => props.messages.length, scrollToBottom)
watch(() => props.isTyping, scrollToBottom)
</script>

<style scoped>
.chat-window {
  flex: 1;
  display: flex;
  flex-direction: column;
  height: 100vh;
  overflow: hidden;
  position: relative;
}

/* Header */
.chat-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 24px;
  border-bottom: 1px solid var(--border);
  background: rgba(10, 10, 18, 0.8);
  backdrop-filter: blur(20px);
  position: sticky;
  top: 0;
  z-index: 5;
}

.header-title {
  font-size: 15px;
  font-weight: 600;
  color: var(--text-primary);
}
.header-subtitle {
  font-size: 12px;
  color: var(--text-muted);
  margin-top: 1px;
}

/* 訊息區域 */
.messages-area {
  flex: 1;
  overflow-y: auto;
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 20px;
  scroll-behavior: smooth;
}

/* 歡迎畫面 */
.welcome {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  gap: 16px;
  padding: 60px 20px;
  animation: fadeInUp 0.5s ease;
}

.welcome-icon {
  width: 72px;
  height: 72px;
  background: var(--accent-gradient);
  border-radius: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32px;
  color: white;
  box-shadow: 0 8px 40px var(--accent-glow);
  animation: float 4s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-8px); }
}

.welcome-title {
  font-size: 26px;
  font-weight: 700;
  color: var(--text-primary);
  letter-spacing: -0.5px;
}

.welcome-sub {
  font-size: 15px;
  color: var(--text-secondary);
  max-width: 400px;
}

.suggestions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  justify-content: center;
  margin-top: 8px;
}

.suggestion-chip {
  padding: 8px 16px;
  background: var(--bg-glass);
  border: 1px solid var(--border);
  border-radius: 99px;
  color: var(--text-secondary);
  font-family: var(--font);
  font-size: 13px;
  cursor: pointer;
  transition: all var(--transition);
}
.suggestion-chip:hover {
  background: rgba(124,58,237,0.12);
  border-color: var(--border-accent);
  color: var(--text-primary);
  transform: translateY(-1px);
}

/* 訊息列表 */
.messages-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
  width: 100%;
  max-width: 800px;
  margin: 0 auto;
}
</style>
