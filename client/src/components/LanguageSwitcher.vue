<template>
  <div class="language-switcher" :class="{ 'is-rail': isRail }">
    <button
      class="language-button"
      type="button"
      aria-haspopup="true"
      :aria-expanded="isDropdownOpen ? 'true' : 'false'"
      @click="toggleDropdown"
      @blur="handleBlur"
      @mouseenter="onTipEnter"
      @focus="onTipEnter"
      @mouseleave="scheduleHideTooltip"
    >
      <svg
        width="20"
        height="20"
        viewBox="0 0 20 20"
        fill="none"
        class="globe-icon"
        aria-hidden="true"
      >
        <circle cx="10" cy="10" r="7.5" stroke="currentColor" stroke-width="1.5"/>
        <path d="M3 10H17" stroke="currentColor" stroke-width="1.5"/>
        <path d="M10 3C10 3 7.5 5.5 7.5 10C7.5 14.5 10 17 10 17" stroke="currentColor" stroke-width="1.5"/>
        <path d="M10 3C10 3 12.5 5.5 12.5 10C12.5 14.5 10 17 10 17" stroke="currentColor" stroke-width="1.5"/>
      </svg>
      <span class="language-label" :class="{ 'visually-hidden': isRail }">{{ localeName }}</span>
      <svg
        v-if="!isRail"
        class="chevron"
        aria-hidden="true"
        :class="{ 'chevron-open': isDropdownOpen }"
        width="16"
        height="16"
        viewBox="0 0 16 16"
        fill="none"
      >
        <path d="M4 6L8 10L12 6" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
      </svg>
    </button>

    <div v-if="isDropdownOpen" class="dropdown-menu">
      <button
        v-for="locale in availableLocales"
        :key="locale"
        type="button"
        class="dropdown-item"
        :class="{ active: currentLocale === locale }"
        :aria-current="currentLocale === locale ? 'true' : null"
        @mousedown.prevent="selectLanguage(locale)"
      >
        <span class="language-name">{{ getLanguageName(locale) }}</span>
        <svg
          v-if="currentLocale === locale"
          width="18"
          height="18"
          viewBox="0 0 18 18"
          fill="none"
          class="check-icon"
          aria-hidden="true"
        >
          <path d="M4 9L7.5 12.5L14 6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useI18n } from '../composables/useI18n'
import { useSidebar } from '../composables/useSidebar'

const { currentLocale, setLocale, availableLocales, localeName } = useI18n()

const { isRail, showTooltip, hideTooltip, scheduleHideTooltip } = useSidebar()

const isDropdownOpen = ref(false)

const onTipEnter = (event) => {
  if (isRail.value && !isDropdownOpen.value) showTooltip(event, localeName.value)
}

const languageNames = {
  en: 'English',
  ja: '日本語'
}

const getLanguageName = (locale) => {
  return languageNames[locale] || locale
}

const toggleDropdown = () => {
  hideTooltip()
  isDropdownOpen.value = !isDropdownOpen.value
}

const handleBlur = () => {
  // Delay to allow mousedown events on dropdown items to fire first
  setTimeout(() => {
    isDropdownOpen.value = false
  }, 200)
}

const selectLanguage = (locale) => {
  setLocale(locale)
  isDropdownOpen.value = false
}
</script>

<style scoped>
.language-switcher {
  position: relative;
}

.language-button {
  width: 100%;
  display: flex;
  align-items: center;
  gap: var(--space-2);
  padding: var(--space-2) var(--space-3);
  min-height: 40px;
  background: transparent;
  border: 1px solid var(--sidebar-border);
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: background-color 0.15s ease;
  font-family: inherit;
  font-size: 0.875rem;
  color: var(--sidebar-text);
}

.is-rail .language-button {
  justify-content: center;
  gap: 0;
  padding-left: 0;
  padding-right: 0;
}

.language-button:hover {
  background: var(--sidebar-hover-bg);
  color: var(--sidebar-text-active);
}

.language-button:focus-visible,
.dropdown-item:focus-visible {
  outline-color: var(--sidebar-focus-ring);
}

.globe-icon,
.chevron {
  flex-shrink: 0;
  color: var(--sidebar-text-muted);
}

.language-label {
  flex: 1;
  min-width: 0;
  text-align: left;
  font-weight: 500;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.chevron {
  transition: transform 0.2s ease;
  transform: rotate(180deg);
}

.chevron-open {
  transform: rotate(0deg);
}

/* Opens upward: the switcher sits at the bottom of the sidebar */
.dropdown-menu {
  position: absolute;
  bottom: calc(100% + var(--space-2));
  left: 0;
  right: 0;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-lg);
  z-index: 10;
  overflow: hidden;
}

/* In the rail the menu opens to the right of the sidebar (the footer does not clip) */
.is-rail .dropdown-menu {
  bottom: 0;
  left: calc(100% + var(--space-3));
  right: auto;
  min-width: calc(var(--space-10) * 4);
}

.dropdown-item {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-3);
  padding: var(--space-3) var(--space-4);
  background: none;
  border: none;
  text-align: left;
  cursor: pointer;
  transition: background-color 0.15s ease;
  font-family: inherit;
  font-size: 0.875rem;
  font-weight: 500;
  color: #334155;
}

.dropdown-item:hover {
  background: var(--bg);
}

.dropdown-item:focus-visible {
  outline-color: var(--focus-ring);
  outline-offset: -2px;
}

.dropdown-item.active {
  background: var(--primary-soft);
  color: var(--primary-hover);
}

.language-name {
  flex: 1;
}

.check-icon {
  color: var(--primary-hover);
  flex-shrink: 0;
}
</style>
