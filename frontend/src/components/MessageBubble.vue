<template>
  <div class="message" :class="role">
    <!-- 頭像 -->
    <div class="avatar">
      <span v-if="role === 'assistant'">✦</span>
      <span v-else>👤</span>
    </div>

    <!-- 訊息內容 -->
    <div class="bubble-wrapper">
      <!-- 打字動畫 -->
      <div class="bubble typing-bubble" v-if="isTyping">
        <span class="typing-dot"></span>
        <span class="typing-dot"></span>
        <span class="typing-dot"></span>
      </div>

      <!-- 正常訊息 -->
      <div class="bubble" v-else>
        <div class="bubble-text" v-html="formattedContent"></div>

        <!-- 推理步驟 -->
        <ThinkingSteps v-if="role === 'assistant' && thoughtSteps.length > 0" :steps="thoughtSteps" />

        <!-- 來源卡片 -->
        <SourceCard v-if="role === 'assistant' && sources.length > 0" :sources="sources" />

        <!-- 搜尋標籤 -->
        <div class="search-badge" v-if="role === 'assistant' && needsSearch">
          🌐 已搜尋網路
        </div>
      </div>

      <!-- 時間戳 -->
      <div class="message-time" v-if="!isTyping">{{ timeStr }}</div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import ThinkingSteps from './ThinkingSteps.vue'
import SourceCard from './SourceCard.vue'

const props = defineProps({
  role: { type: String, required: true }, // 'user' | 'assistant'
  content: { type: String, default: '' },
  thoughtSteps: { type: Array, default: () => [] },
  sources: { type: Array, default: () => [] },
  needsSearch: { type: Boolean, default: false },
  isTyping: { type: Boolean, default: false },
  timestamp: { type: Number, default: () => Date.now() },
})

const formattedContent = computed(() => {
  let text = props.content || ''
  // 簡易 Markdown → HTML 轉換
  text = text
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.+?)\*/g, '<em>$1</em>')
    .replace(/`(.+?)`/g, '<code>$1</code>')
    .replace(/\n\n/g, '</p><p>')
    .replace(/\n/g, '<br>')
    .replace(/^(.+)$/, '<p>$1</p>')
  return text
})

const timeStr = computed(() => {
  return new Date(props.timestamp).toLocaleTimeString('zh-TW', {
    hour: '2-digit',
    minute: '2-digit',
  })
})
</script>

<style scoped>
.message {
  display: flex;
  gap: 12px;
  animation: fadeInUp 0.3s ease;
  max-width: 100%;
}

.message.user {
  flex-direction: row-reverse;
}

.avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  flex-shrink: 0;
  margin-top: 2px;
}

.message.assistant .avatar {
  background: var(--accent-gradient);
  box-shadow: 0 4px 16px var(--accent-glow);
  color: white;
}

.message.user .avatar {
  background: rgba(255,255,255,0.08);
  color: var(--text-secondary);
}

.bubble-wrapper {
  display: flex;
  flex-direction: column;
  gap: 4px;
  max-width: calc(100% - 52px);
}

.message.user .bubble-wrapper {
  align-items: flex-end;
}

.bubble {
  padding: 12px 16px;
  border-radius: var(--radius-lg);
  font-size: 14.5px;
  line-height: 1.7;
  max-width: 680px;
}

.message.assistant .bubble {
  background: var(--bg-glass);
  border: 1px solid var(--border);
  border-top-left-radius: 4px;
  color: var(--text-primary);
}

.message.user .bubble {
  background: var(--accent-gradient);
  border-top-right-radius: 4px;
  color: white;
  box-shadow: 0 4px 20px var(--accent-glow);
}

.bubble-text :deep(p) { margin-bottom: 8px; }
.bubble-text :deep(p:last-child) { margin-bottom: 0; }
.bubble-text :deep(strong) { font-weight: 600; }

/* 打字動畫 */
.typing-bubble {
  display: flex;
  align-items: center;
  gap: 5px;
  padding: 14px 18px;
  background: var(--bg-glass);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  border-top-left-radius: 4px;
}

.typing-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--accent-1);
  animation: typing-dot 1.4s ease-in-out infinite;
}
.typing-dot:nth-child(2) { animation-delay: 0.2s; }
.typing-dot:nth-child(3) { animation-delay: 0.4s; }

.message-time {
  font-size: 11px;
  color: var(--text-muted);
  padding: 0 4px;
}

.search-badge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  margin-top: 8px;
  padding: 3px 10px;
  background: rgba(124,58,237,0.12);
  border: 1px solid rgba(124,58,237,0.25);
  border-radius: 99px;
  font-size: 11px;
  font-weight: 500;
  color: #a78bfa;
}
</style>
