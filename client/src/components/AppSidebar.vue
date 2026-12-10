<template>
  <div class="sidebar-slot" :class="{ rail: isSlotRail, overlay: isOverlay }">
    <aside
      id="app-sidebar"
      class="sidebar"
      :class="{ open, rail: isRail, overlay: isOverlay }"
    >
      <div class="sidebar-brand">
        <span class="brand-mark" aria-hidden="true">
          <AppIcon name="inventory" :size="22" />
        </span>
        <span class="brand-text" :class="{ 'visually-hidden': isRail }">
          <span class="brand-name" :title="isRail ? null : t('nav.companyName')">{{ t('nav.companyName') }}</span>
          <span class="brand-subtitle" :title="isRail ? null : t('nav.subtitle')">{{ t('nav.subtitle') }}</span>
        </span>
      </div>

      <nav class="sidebar-nav" :aria-label="t('nav.menu')">
        <ul>
          <li v-for="item in items" :key="item.to">
            <router-link
              :to="item.to"
              exact-active-class="active"
              class="nav-link"
              @mouseenter="onTipEnter($event, t(item.label))"
              @focus="onTipEnter($event, t(item.label))"
              @mouseleave="scheduleHideTooltip"
              @blur="hideTooltip"
            >
              <AppIcon :name="item.icon" />
              <span class="nav-label" :class="{ 'visually-hidden': isRail }">{{ t(item.label) }}</span>
            </router-link>
          </li>
        </ul>
      </nav>

      <div class="sidebar-footer">
        <button
          v-if="showToggle"
          id="sidebar-toggle"
          type="button"
          class="sidebar-toggle"
          aria-controls="app-sidebar"
          :aria-expanded="isRail ? 'false' : 'true'"
          :aria-label="toggleLabel"
          @click="toggle"
          @mouseenter="onTipEnter($event, toggleLabel)"
          @focus="onTipEnter($event, toggleLabel)"
          @mouseleave="scheduleHideTooltip"
          @blur="hideTooltip"
        >
          <AppIcon :name="isRail ? 'chevron-right' : 'chevron-left'" />
          <span class="toggle-label" :class="{ 'visually-hidden': isRail }" aria-hidden="true">{{ toggleLabel }}</span>
        </button>
        <slot name="footer" />
      </div>

      <!-- Fixed-position tooltip: escapes the nav's overflow clipping. Labels are already exposed to assistive tech. -->
      <div
        class="sidebar-tooltip"
        :class="{ visible: tooltip.visible && isRail }"
        :style="{ top: `${tooltip.top}px`, left: `${tooltip.left}px` }"
        aria-hidden="true"
        @mouseenter="cancelHideTooltip"
        @mouseleave="hideTooltip"
      >{{ tooltip.text }}</div>
    </aside>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import AppIcon from './AppIcon.vue'
import { useI18n } from '../composables/useI18n'
import { useSidebar } from '../composables/useSidebar'

defineProps({
  open: { type: Boolean, default: false }
})

const { t } = useI18n()
const {
  isRail,
  isSlotRail,
  isOverlay,
  showToggle,
  tooltip,
  toggle,
  showTooltip,
  hideTooltip,
  scheduleHideTooltip,
  cancelHideTooltip
} = useSidebar()

const toggleLabel = computed(() => (isRail.value ? t('nav.expandSidebar') : t('nav.collapseSidebar')))

// Tooltips only make sense when labels are hidden
const onTipEnter = (event, text) => {
  if (isRail.value) showTooltip(event, text)
}

const items = [
  { to: '/', icon: 'overview', label: 'nav.overview' },
  { to: '/inventory', icon: 'inventory', label: 'nav.inventory' },
  { to: '/orders', icon: 'orders', label: 'nav.orders' },
  { to: '/spending', icon: 'finance', label: 'nav.finance' },
  { to: '/demand', icon: 'demand', label: 'nav.demandForecast' },
  { to: '/reports', icon: 'reports', label: 'nav.reports' }
]
</script>

<style scoped>
/* In-flow column: its width drives the layout, the aside may overflow it (overlay) */
.sidebar-slot {
  width: var(--sidebar-width);
  flex-shrink: 0;
  height: 100vh;
  height: 100dvh;
  position: sticky;
  top: 0;
  z-index: var(--z-sidebar);
  transition: width 0.2s ease;
}

.sidebar-slot.rail {
  width: var(--sidebar-width-collapsed);
}

.sidebar-slot.overlay {
  z-index: var(--z-drawer);
}

.sidebar {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  background: var(--sidebar-bg);
  color: var(--sidebar-text);
}

/* Temporary expanded panel above the content (600px to 899px) */
.sidebar.overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: var(--sidebar-width);
  box-shadow: var(--shadow-lg);
}

.sidebar-brand {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-6) var(--space-3) var(--space-5);
  min-width: 0;
  overflow: hidden;
}

.brand-mark {
  width: var(--space-10);
  height: var(--space-10);
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: var(--radius-md);
  background: var(--primary-hover);
  color: var(--sidebar-text-active);
}

.brand-text {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  min-width: 0;
}

.brand-name {
  font-size: 1.125rem;
  font-weight: 700;
  letter-spacing: -0.025em;
  color: var(--sidebar-text-active);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.brand-subtitle {
  font-size: 0.75rem;
  color: var(--sidebar-text-muted);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.sidebar-nav {
  flex: 1;
  min-height: 0;
  overflow-y: auto;
  overflow-x: hidden;
  padding: var(--space-2) var(--space-3);
}

.sidebar-nav ul {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
}

.nav-link,
.sidebar-toggle {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  min-height: 40px;
  padding: var(--space-2) var(--space-3);
  border-radius: var(--radius-md);
  color: var(--sidebar-text);
  text-decoration: none;
  font-size: 0.875rem;
  font-weight: 500;
  position: relative;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.sidebar-toggle {
  width: 100%;
  border: none;
  background: transparent;
  font-family: inherit;
  text-align: left;
  cursor: pointer;
}

.nav-link:hover,
.sidebar-toggle:hover {
  background: var(--sidebar-hover-bg);
  color: var(--sidebar-text-active);
}

.nav-link:focus-visible,
.sidebar-toggle:focus-visible {
  outline-color: var(--sidebar-focus-ring);
}

.nav-link.active {
  background: var(--sidebar-active-bg);
  color: var(--sidebar-text-active);
  font-weight: 600;
}

/* Non-color active cue: accent bar on the left edge */
.nav-link.active::before {
  content: '';
  position: absolute;
  left: 0;
  top: var(--space-2);
  bottom: var(--space-2);
  width: 3px;
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
  background: var(--sidebar-accent);
}

.nav-link .app-icon,
.sidebar-toggle .app-icon {
  flex-shrink: 0;
}

.nav-label,
.toggle-label {
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.sidebar.rail .nav-link,
.sidebar.rail .sidebar-toggle {
  justify-content: center;
  gap: 0;
  padding-left: 0;
  padding-right: 0;
}

.sidebar-footer {
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
  padding: var(--space-3);
  border-top: 1px solid var(--sidebar-border);
}

.sidebar-tooltip {
  position: fixed;
  z-index: var(--z-drawer);
  margin-left: var(--space-2);
  transform: translateY(-50%);
  padding: var(--space-1) var(--space-2);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm);
  background: var(--surface);
  color: var(--text);
  box-shadow: var(--shadow-md);
  font-size: 0.813rem;
  font-weight: 500;
  white-space: nowrap;
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
  transition: opacity 0.15s ease, visibility 0s linear 0.15s;
}

.sidebar-tooltip.visible {
  opacity: 1;
  visibility: visible;
  pointer-events: auto;
  transition: opacity 0.15s ease, visibility 0s;
}

/* Below 600px: off-canvas drawer, always expanded, no toggle */
@media (max-width: 599px) {
  .sidebar-slot {
    display: contents;
  }

  .sidebar {
    position: fixed;
    top: 0;
    left: 0;
    bottom: 0;
    width: var(--sidebar-width);
    height: 100vh;
    height: 100dvh;
    z-index: var(--z-drawer);
    max-width: 85vw;
    transform: translateX(-100%);
    visibility: hidden;
    transition: transform 0.2s ease, visibility 0s linear 0.2s;
    box-shadow: var(--shadow-lg);
  }

  .sidebar.open {
    transform: translateX(0);
    visibility: visible;
    transition: transform 0.2s ease, visibility 0s;
  }

  .sidebar-tooltip {
    display: none;
  }
}
</style>
