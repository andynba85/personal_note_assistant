<template>
  <div class="thought-steps" v-if="steps.length > 0">
    <div class="steps-header">
      <span class="steps-icon">🧠</span>
      <span>推理步驟</span>
      <button class="toggle-btn" @click="expanded = !expanded">
        {{ expanded ? '收合' : '展開' }}
      </button>
    </div>
    <transition name="expand">
      <div class="steps-body" v-if="expanded">
        <div
          v-for="(step, i) in steps"
          :key="i"
          class="step-item"
          :style="{ animationDelay: `${i * 0.1}s` }"
        >
          <div class="step-connector" v-if="i < steps.length - 1"></div>
          <div class="step-dot"></div>
          <div class="step-content">
            <div class="step-name">{{ step.step }}</div>
            <div class="step-detail" v-if="step.detail">{{ step.detail }}</div>
          </div>
        </div>
      </div>
    </transition>
  </div>
</template>

<script setup>
import { ref } from 'vue'

defineProps({
  steps: { type: Array, default: () => [] },
})

const expanded = ref(false)
</script>

<style scoped>
.thought-steps {
  margin: 8px 0 4px;
  border-radius: var(--radius-md);
  background: rgba(124, 58, 237, 0.06);
  border: 1px solid rgba(124, 58, 237, 0.15);
  overflow: hidden;
}

.steps-header {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 14px;
  font-size: 13px;
  font-weight: 600;
  color: #a78bfa;
  cursor: pointer;
}

.steps-icon { font-size: 15px; }

.toggle-btn {
  margin-left: auto;
  background: transparent;
  border: 1px solid rgba(124, 58, 237, 0.3);
  border-radius: 6px;
  color: #a78bfa;
  font-size: 11px;
  font-family: var(--font);
  padding: 2px 8px;
  cursor: pointer;
  transition: all var(--transition);
}
.toggle-btn:hover { background: rgba(124,58,237,0.15); }

.steps-body {
  padding: 4px 14px 12px;
  display: flex;
  flex-direction: column;
  gap: 0;
}

.step-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  position: relative;
  animation: slideIn 0.3s ease both;
  padding: 6px 0;
}

.step-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--accent-gradient);
  flex-shrink: 0;
  margin-top: 5px;
  box-shadow: 0 0 8px var(--accent-glow);
}

.step-connector {
  position: absolute;
  left: 3.5px;
  top: 20px;
  bottom: -6px;
  width: 1px;
  background: rgba(124,58,237,0.25);
}

.step-content { flex: 1; }

.step-name {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-primary);
}

.step-detail {
  font-size: 12px;
  color: var(--text-secondary);
  margin-top: 2px;
  line-height: 1.5;
}

/* 過渡動畫 */
.expand-enter-active, .expand-leave-active {
  transition: all 0.3s ease;
  max-height: 400px;
  overflow: hidden;
}
.expand-enter-from, .expand-leave-to {
  max-height: 0;
  opacity: 0;
}
</style>
