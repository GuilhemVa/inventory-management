<template>
  <div class="backlog">
    <div class="page-header">
      <h2>{{ t('backlog.title') }}</h2>
      <p>{{ t('backlog.description') }}</p>
    </div>

    <div v-if="loading" class="loading" role="status">{{ t('common.loading') }}</div>
    <div v-else-if="error" class="error" role="alert">{{ error }}</div>
    <div v-else>
      <div class="stats-grid">
        <div class="stat-card danger">
          <div class="stat-label">{{ t('backlog.highPriority') }}</div>
          <div class="stat-value">{{ priorityCounts.high }}</div>
        </div>
        <div class="stat-card warning">
          <div class="stat-label">{{ t('backlog.mediumPriority') }}</div>
          <div class="stat-value">{{ priorityCounts.medium }}</div>
        </div>
        <div class="stat-card info">
          <div class="stat-label">{{ t('backlog.lowPriority') }}</div>
          <div class="stat-value">{{ priorityCounts.low }}</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">{{ t('backlog.totalItems') }}</div>
          <div class="stat-value">{{ rows.length }}</div>
        </div>
      </div>

      <p v-if="hasActiveFilters" class="filter-note" role="note">{{ t('backlog.filtersNotApplied') }}</p>

      <div class="card">
        <div class="card-header">
          <h3 class="card-title">{{ t('backlog.cardTitle') }} ({{ rows.length }})</h3>
        </div>
        <div v-if="rows.length === 0" class="empty-state">
          <p>{{ t('backlog.empty') }}</p>
        </div>
        <div v-else class="table-container">
          <table class="backlog-table">
            <thead>
              <tr>
                <th scope="col">{{ t('backlog.table.orderId') }}</th>
                <th scope="col">{{ t('backlog.table.sku') }}</th>
                <th scope="col">{{ t('backlog.table.itemName') }}</th>
                <th scope="col">{{ t('backlog.table.quantityNeeded') }}</th>
                <th scope="col">{{ t('backlog.table.quantityAvailable') }}</th>
                <th scope="col">{{ t('backlog.table.shortage') }}</th>
                <th scope="col">{{ t('backlog.table.daysDelayed') }}</th>
                <th scope="col">{{ t('backlog.table.priority') }}</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="item in rows" :key="item.id">
                <td><strong>{{ item.order_id }}</strong></td>
                <td><strong>{{ item.item_sku }}</strong></td>
                <td>{{ translateProductName(item.item_name) }}</td>
                <td>{{ item.quantity_needed.toLocaleString() }}</td>
                <td>{{ item.quantity_available.toLocaleString() }}</td>
                <td>
                  <span class="badge danger">
                    {{ t('backlog.unitsShort', { count: item.shortage.toLocaleString() }) }}
                  </span>
                </td>
                <td>
                  <span :class="item.isLongDelay ? 'delay-long' : 'delay-short'">
                    {{ t('backlog.daysCount', { count: item.days_delayed }) }}
                  </span>
                </td>
                <td>
                  <span :class="['badge', item.priorityClass]">
                    {{ item.priorityLabel }}
                  </span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { api } from '../api'
import { useFilters } from '../composables/useFilters'
import { useI18n } from '../composables/useI18n'

// A delay beyond this many days is highlighted as severe (danger color instead of warning)
const LONG_DELAY_DAYS = 7

const KNOWN_PRIORITIES = ['high', 'medium', 'low']

export default {
  name: 'Backlog',
  setup() {
    const { t, translateProductName } = useI18n()
    const loading = ref(true)
    const error = ref(null)
    const backlogItems = ref([])

    // Only used to tell the user that the filters are ignored on this page
    const { hasActiveFilters } = useFilters()

    // Deliberately NOT filtered by Location/Category/Period/Status and no filter watcher:
    // backlog items carry no warehouse or category, and their SKUs do not exist in the
    // inventory data, so the previous "SKU whitelist from /api/inventory" approach could
    // only ever produce an empty list. Month/status do not apply either (no time
    // dimension for inventory). Filtering needs warehouse/category on BacklogItem (backend).
    const loadBacklog = async () => {
      try {
        loading.value = true
        error.value = null
        backlogItems.value = await api.getBacklog()
      } catch (err) {
        error.value = t('backlog.loadError')
        console.error('Load error:', err)
      } finally {
        loading.value = false
      }
    }

    // Derived once per data/locale change: shortage, delay severity and priority display
    const rows = computed(() => {
      return backlogItems.value.map(item => {
        const priority = KNOWN_PRIORITIES.includes(item.priority) ? item.priority : null
        return {
          ...item,
          // Never negative, even if available stock exceeds the need
          shortage: Math.max(0, item.quantity_needed - item.quantity_available),
          isLongDelay: item.days_delayed > LONG_DELAY_DAYS,
          // Map priority to the shared badge colors (danger/warning/info), like Orders does for status
          priorityClass: { high: 'danger', medium: 'warning', low: 'info' }[priority] || 'info',
          priorityLabel: priority ? t(`priority.${priority}`) : item.priority
        }
      })
    })

    const priorityCounts = computed(() => {
      const counts = { high: 0, medium: 0, low: 0 }
      for (const item of backlogItems.value) {
        if (item.priority in counts) counts[item.priority]++
      }
      return counts
    })

    onMounted(loadBacklog)

    return {
      t,
      loading,
      error,
      rows,
      priorityCounts,
      hasActiveFilters,
      translateProductName
    }
  }
}
</script>

<style scoped>
.backlog-table {
  min-width: 860px;
}

.empty-state {
  padding: var(--space-10) var(--space-6);
  text-align: center;
  color: var(--success);
  font-size: 1.125rem;
  font-weight: 600;
}

.filter-note {
  margin-bottom: var(--space-4);
  padding: var(--space-3) var(--space-4);
  background: var(--primary-soft);
  border: 1px solid var(--info-bg);
  border-radius: var(--radius-md);
  color: var(--info-text);
  font-size: 0.875rem;
}

.delay-long {
  color: var(--danger);
  font-weight: 600;
}

.delay-short {
  color: var(--warning);
  font-weight: 600;
}
</style>
