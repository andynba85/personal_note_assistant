<template>
  <div class="input-bar">
    <div class="input-wrapper" :class="{ focused }">
      <textarea
        id="chat-input"
        ref="textareaRef"
        v-model="inputText"
        placeholder="輸入你的問題，例如：台灣最新 AI 新聞有哪些？"
        :disabled="disabled"
        @keydown.enter.exact.prevent="handleSend"
        @keydown.shift.enter="addNewLine"
        @focus="focused = true"
        @blur="focused = false"
        @input="autoResize"
        rows="1"
      ></textarea>

      <!-- 工具列 -->
      <div class="input-tools">
        <div class="hint-text">Enter 送出 · Shift+Enter 換行</div>
        <button
          id="send-btn"
          class="send-btn"
          @click="handleSend"
          :disabled="disabled || !inputText.trim()"
          :class="{ 'can-send': inputText.trim() && !disabled }"
        >
          <span v-if="disabled" class="loading">⟳</span>
          <span v-else>↑</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick } from 'vue'

const props = defineProps({
  disabled: { type: Boolean, default: false },
})

const emit = defineEmits(['send'])

const inputText = ref('')
const focused = ref(false)
const textareaRef = ref(null)

function handleSend() {
  const text = inputText.value.trim()
  if (!text || props.disabled) return
  emit('send', text)
  inputText.value = ''
  nextTick(() => {
    if (textareaRef.value) {
      textareaRef.value.style.height = 'auto'
    }
  })
}

function addNewLine() {
  // Shift+Enter 允許換行（預設行為）
}

function autoResize() {
  const el = textareaRef.value
  if (!el) return
  el.style.height = 'auto'
  el.style.height = Math.min(el.scrollHeight, 160) + 'px'
}
</script>

<style scoped>
.input-bar {
  padding: 16px 24px 20px;
  background: linear-gradient(to top, var(--bg-primary) 70%, transparent);
}

.input-wrapper {
  background: var(--bg-input);
  border: 1px solid var(--border);
  border-radius: var(--radius-xl);
  padding: 12px 12px 10px 18px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  transition: all var(--transition);
}

.input-wrapper.focused {
  border-color: var(--border-accent);
  box-shadow: 0 0 0 3px rgba(124, 58, 237, 0.1), 0 8px 32px rgba(0,0,0,0.3);
}

textarea {
  background: transparent;
  border: none;
  outline: none;
  resize: none;
  color: var(--text-primary);
  font-family: var(--font);
  font-size: 15px;
  line-height: 1.6;
  min-height: 26px;
  max-height: 160px;
  overflow-y: auto;
}

textarea::placeholder { color: var(--text-muted); }
textarea:disabled { opacity: 0.5; cursor: not-allowed; }

.input-tools {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.hint-text {
  font-size: 11px;
  color: var(--text-muted);
}

.send-btn {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  border: 1px solid var(--border);
  background: var(--bg-glass);
  color: var(--text-muted);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  transition: all var(--transition);
  flex-shrink: 0;
}

.send-btn.can-send {
  background: var(--accent-gradient);
  border-color: transparent;
  color: white;
  box-shadow: 0 4px 16px var(--accent-glow);
}

.send-btn.can-send:hover {
  transform: scale(1.08);
  box-shadow: 0 6px 22px var(--accent-glow);
}

.send-btn:disabled { opacity: 0.4; cursor: not-allowed; }

.loading {
  display: inline-block;
  animation: spin 1s linear infinite;
}

@keyframes spin { to { transform: rotate(360deg); } }
</style>
