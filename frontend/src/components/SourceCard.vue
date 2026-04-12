<template>
  <div class="source-list" v-if="sources.length > 0">
    <div class="source-header">
      <span>🔗</span>
      <span>參考來源 ({{ sources.length }})</span>
    </div>
    <div class="source-cards">
      <a
        v-for="(src, i) in sources"
        :key="i"
        :href="src.url"
        target="_blank"
        rel="noopener noreferrer"
        class="source-card"
      >
        <div class="source-favicon">
          <img
            :src="`https://www.google.com/s2/favicons?domain=${getDomain(src.url)}&sz=32`"
            :alt="getDomain(src.url)"
            @error="handleFaviconError"
          />
        </div>
        <div class="source-body">
          <div class="source-title">{{ src.title || '無標題' }}</div>
          <div class="source-domain">{{ getDomain(src.url) }}</div>
          <div class="source-snippet" v-if="src.snippet">{{ src.snippet }}</div>
        </div>
        <div class="source-arrow">↗</div>
      </a>
    </div>
  </div>
</template>

<script setup>
defineProps({
  sources: { type: Array, default: () => [] },
})

function getDomain(url) {
  try {
    return new URL(url).hostname.replace('www.', '')
  } catch {
    return url
  }
}

function handleFaviconError(e) {
  e.target.style.display = 'none'
  e.target.parentElement.textContent = '🌐'
}
</script>

<style scoped>
.source-list {
  margin-top: 10px;
}

.source-header {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 12px;
  font-weight: 600;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.8px;
  margin-bottom: 8px;
}

.source-cards {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.source-card {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  padding: 10px 12px;
  border-radius: var(--radius-md);
  background: var(--bg-glass);
  border: 1px solid var(--border);
  text-decoration: none;
  transition: all var(--transition);
  animation: fadeInUp 0.3s ease both;
}
.source-card:hover {
  background: var(--bg-glass-hover);
  border-color: var(--border-accent);
  transform: translateX(2px);
}

.source-favicon {
  width: 22px;
  height: 22px;
  border-radius: 4px;
  overflow: hidden;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  background: rgba(255,255,255,0.05);
  margin-top: 2px;
}
.source-favicon img { width: 16px; height: 16px; object-fit: contain; }

.source-body { flex: 1; min-width: 0; }

.source-title {
  font-size: 13px;
  font-weight: 500;
  color: var(--text-primary);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  margin-bottom: 2px;
}

.source-domain {
  font-size: 11px;
  color: #7c3aed;
  margin-bottom: 4px;
}

.source-snippet {
  font-size: 12px;
  color: var(--text-secondary);
  line-height: 1.5;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.source-arrow {
  font-size: 14px;
  color: var(--text-muted);
  flex-shrink: 0;
  padding-top: 2px;
}
</style>
