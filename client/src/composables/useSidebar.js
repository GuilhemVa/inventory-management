import { ref, computed, nextTick } from 'vue'

const STORAGE_KEY = 'sidebar-collapsed'
const TOOLTIP_HIDE_DELAY = 120

const readCollapsed = () => {
  try {
    return window.localStorage.getItem(STORAGE_KEY) === 'true'
  } catch (err) {
    return false
  }
}

const writeCollapsed = (value) => {
  try {
    window.localStorage.setItem(STORAGE_KEY, String(value))
  } catch (err) {
    // Storage unavailable (private mode, blocked): the preference lasts for the session only
  }
}

const hasWindow = typeof window !== 'undefined' && !!window.matchMedia
const wideQuery = hasWindow ? window.matchMedia('(min-width: 900px)') : null
const midQuery = hasWindow ? window.matchMedia('(min-width: 600px) and (max-width: 899px)') : null

// Shared state (module singleton)
const collapsed = ref(hasWindow ? readCollapsed() : false)
const overlayOpen = ref(false)
const isWide = ref(wideQuery ? wideQuery.matches : true)
const isMid = ref(midQuery ? midQuery.matches : false)

const tooltip = ref({ text: '', top: 0, left: 0, visible: false })
let hideTimer = null

const clearHideTimer = () => {
  if (hideTimer) {
    clearTimeout(hideTimer)
    hideTimer = null
  }
}

const hideTooltip = () => {
  clearHideTimer()
  tooltip.value = { ...tooltip.value, visible: false }
}

const scheduleHideTooltip = () => {
  clearHideTimer()
  hideTimer = setTimeout(hideTooltip, TOOLTIP_HIDE_DELAY)
}

const showTooltip = (event, text) => {
  const el = event.currentTarget
  if (!el || !text) return
  clearHideTimer()
  const rect = el.getBoundingClientRect()
  tooltip.value = {
    text,
    top: rect.top + rect.height / 2,
    left: rect.right,
    visible: true
  }
}

const closeOverlay = ({ restoreFocus = false } = {}) => {
  if (!overlayOpen.value) return
  overlayOpen.value = false
  if (restoreFocus) {
    nextTick(() => document.getElementById('sidebar-toggle')?.focus())
  }
}

const toggle = () => {
  hideTooltip()
  if (isWide.value) {
    collapsed.value = !collapsed.value
    writeCollapsed(collapsed.value)
  } else if (isMid.value) {
    overlayOpen.value = !overlayOpen.value
  }
}

// Icons-only rail: collapsed preference at >= 900px, default at 600-899px unless the overlay is open
const isRail = computed(() =>
  (isWide.value && collapsed.value) || (isMid.value && !overlayOpen.value)
)

// The in-flow column stays a rail whenever the sidebar is not fully expanded in flow
const isSlotRail = computed(() => (isWide.value && collapsed.value) || isMid.value)

const isOverlay = computed(() => isMid.value && overlayOpen.value)
const showToggle = computed(() => isWide.value || isMid.value)

let initialized = false

const init = () => {
  if (initialized || !hasWindow) return
  initialized = true

  const onChange = () => {
    isWide.value = wideQuery.matches
    isMid.value = midQuery.matches
    if (!isMid.value) overlayOpen.value = false
    hideTooltip()
  }
  wideQuery.addEventListener('change', onChange)
  midQuery.addEventListener('change', onChange)

  window.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape') return
    hideTooltip()
    closeOverlay({ restoreFocus: true })
  })
}

export function useSidebar() {
  init()
  return {
    collapsed,
    overlayOpen,
    isRail,
    isSlotRail,
    isOverlay,
    showToggle,
    tooltip,
    toggle,
    closeOverlay,
    showTooltip,
    hideTooltip,
    scheduleHideTooltip,
    cancelHideTooltip: clearHideTimer
  }
}
