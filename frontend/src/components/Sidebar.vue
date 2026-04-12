<template>
  <div class="sidebar" :class="{ collapsed: collapsed }">
    <!-- Logo -->
    <div class="sidebar-header">
      <div class="logo" v-if="!collapsed">
        <div class="logo-icon">✦</div>
        <div class="logo-text">
          <span class="logo-title">AI 助理</span>
          <span class="logo-sub">Personal Assistant</span>
        </div>
      </div>
      <div class="logo-icon-only" v-else>✦</div>
      <button class="collapse-btn" @click="$emit('toggle-collapse')" :title="collapsed ? '展開' : '收合'">
        {{ collapsed ? '▶' : '◀' }}
      </button>
    </div>

    <!-- 新對話 -->
    <button class="new-chat-btn" @click="$emit('new-chat')" v-if="!collapsed">
      <span>＋</span> 新對話
    </button>
    <button class="new-chat-btn icon-only" @click="$emit('new-chat')" v-else title="新對話">
      ＋
    </button>

    <!-- 對話歷史列表 -->
    <div class="history-section" v-if="!collapsed">
      <div class="section-label">對話記錄</div>
      <div class="history-list">
        <div
          v-for="session in sessions"
          :key="session.id"
          class="history-item"
          :class="{ active: session.id === currentSessionId }"
          @click="$emit('select-session', session)"
        >
          <span class="history-icon">💬</span>
          <div class="history-content">
            <div class="history-title">{{ session.title }}</div>
            <div class="history-time">{{ session.time }}</div>
          </div>
        </div>
        <div v-if="sessions.length === 0" class="no-history">
          尚無對話記錄
        </div>
      </div>
    </div>

    <!-- 底部 -->
    <div class="sidebar-footer" v-if="!collapsed">
      <div class="status-indicator">
        <span class="status-dot" :class="backendStatus"></span>
        <span class="status-text">{{ statusText }}</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  collapsed: Boolean,
  sessions: { type: Array, default: () => [] },
  currentSessionId: String,
  backendStatus: { type: String, default: 'unknown' }, // 'online' | 'offline' | 'unknown'
})

defineEmits(['toggle-collapse', 'new-chat', 'select-session'])

const statusText = computed(() => {
  if (props.backendStatus === 'online') return '後端連線中'
  if (props.backendStatus === 'offline') return '後端離線'
  return '連線偵測中...'
})
</script>

<style scoped>
.sidebar {
  width: 260px;
  min-width: 260px;
  height: 100vh;
  background: rgba(10, 10, 18, 0.95);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  padding: 16px;
  gap: 12px;
  transition: width 0.3s ease, min-width 0.3s ease;
  position: relative;
  z-index: 10;
}

.sidebar.collapsed {
  width: 64px;
  min-width: 64px;
  padding: 16px 10px;
  align-items: center;
}

.sidebar-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
}

.logo-icon {
  width: 36px;
  height: 36px;
  background: var(--accent-gradient);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  color: white;
  box-shadow: 0 4px 16px var(--accent-glow);
  flex-shrink: 0;
}

.logo-icon-only {
  width: 36px;
  height: 36px;
  background: var(--accent-gradient);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  color: white;
  box-shadow: 0 4px 16px var(--accent-glow);
}

.logo-title {
  display: block;
  font-size: 15px;
  font-weight: 700;
  color: var(--text-primary);
  letter-spacing: 0.3px;
}

.logo-sub {
  display: block;
  font-size: 11px;
  color: var(--text-muted);
  letter-spacing: 0.5px;
}

.collapse-btn {
  background: transparent;
  border: 1px solid var(--border);
  border-radius: 6px;
  color: var(--text-muted);
  cursor: pointer;
  padding: 4px 8px;
  font-size: 12px;
  transition: all var(--transition);
  flex-shrink: 0;
}
.collapse-btn:hover { color: var(--text-primary); border-color: var(--border-accent); }

.new-chat-btn {
  width: 100%;
  padding: 10px 14px;
  background: var(--accent-gradient);
  border: none;
  border-radius: var(--radius-md);
  color: white;
  font-family: var(--font);
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  box-shadow: 0 4px 20px var(--accent-glow);
  transition: all var(--transition);
}
.new-chat-btn:hover { transform: translateY(-1px); box-shadow: 0 6px 25px var(--accent-glow); }
.new-chat-btn.icon-only { width: 44px; padding: 10px; justify-content: center; }

.section-label {
  font-size: 11px;
  font-weight: 600;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 1px;
  padding: 0 4px;
}

.history-section {
  display: flex;
  flex-direction: column;
  gap: 8px;
  flex: 1;
  overflow: hidden;
}

.history-list {
  display: flex;
  flex-direction: column;
  gap: 4px;
  overflow-y: auto;
  flex: 1;
}

.history-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 9px 12px;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: all var(--transition);
  border: 1px solid transparent;
}
.history-item:hover { background: var(--bg-glass-hover); }
.history-item.active { background: rgba(124,58,237,0.12); border-color: var(--border-accent); }

.history-icon { font-size: 14px; flex-shrink: 0; }

.history-title {
  font-size: 13px;
  color: var(--text-primary);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.history-time { font-size: 11px; color: var(--text-muted); margin-top: 1px; }

.no-history {
  text-align: center;
  color: var(--text-muted);
  font-size: 13px;
  padding: 20px 0;
}

.sidebar-footer {
  border-top: 1px solid var(--border);
  padding-top: 12px;
}

.status-indicator {
  display: flex;
  align-items: center;
  gap: 8px;
}

.status-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  flex-shrink: 0;
}
.status-dot.online { background: var(--success); box-shadow: 0 0 8px var(--success); }
.status-dot.offline { background: var(--error); }
.status-dot.unknown { background: var(--text-muted); }

.status-text { font-size: 12px; color: var(--text-muted); }
</style>
