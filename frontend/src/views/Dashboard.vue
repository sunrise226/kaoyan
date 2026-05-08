<template>
  <div class="dashboard">
    <el-row :gutter="20" class="top-cards">
      <el-col :span="6">
        <el-card class="countdown-card">
          <div class="card-label">距离考研</div>
          <div class="card-value" v-if="countdown?.days_remaining != null">
            {{ countdown.days_remaining }} <span class="unit">天</span>
          </div>
          <div class="card-value" v-else>
            <span class="tip">请先设置考研日期</span>
          </div>
          <div class="card-sub" v-if="countdown?.exam_date">
            考试日期：{{ countdown.exam_date }}
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="countdown-card">
          <div class="card-label">已备考</div>
          <div class="card-value" v-if="countdown?.prep_days != null">
            {{ countdown.prep_days }} <span class="unit">天</span>
          </div>
          <div class="card-value" v-else>
            <span class="tip">请先设置备考开始日期</span>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card>
          <div class="card-label">累计学习</div>
          <div class="card-value">{{ stats?.total_study_hours || 0 }} <span class="unit">小时</span></div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card>
          <div class="card-label">打卡次数</div>
          <div class="card-value">{{ stats?.total_check_ins || 0 }} <span class="unit">次</span></div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="12">
        <el-card>
          <template #header>各科学习时长占比</template>
          <v-chart :option="pieOption" style="height: 320px" autoresize />
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>每日学习趋势（近30天）</template>
          <v-chart :option="barOption" style="height: 320px" autoresize />
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="24">
        <el-card>
          <template #header>考研关键时间节点</template>
          <el-timeline>
            <el-timeline-item
              v-for="item in timelines"
              :key="item.id"
              :timestamp="item.date"
              placement="top"
              :type="timelineType(item.type)"
            >
              <el-card shadow="hover">
                <h4>{{ item.title }}</h4>
                <p v-if="item.description" style="color:#909399">{{ item.description }}</p>
                <el-tag size="small">{{ item.type }}</el-tag>
              </el-card>
            </el-timeline-item>
          </el-timeline>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { use } from 'echarts/core'
import { PieChart, BarChart } from 'echarts/charts'
import { TitleComponent, TooltipComponent, LegendComponent, GridComponent } from 'echarts/components'
import { CanvasRenderer } from 'echarts/renderers'
import VChart from 'vue-echarts'
import api from '../api'

use([PieChart, BarChart, TitleComponent, TooltipComponent, LegendComponent, GridComponent, CanvasRenderer])

const countdown = ref(null)
const stats = ref(null)
const timelines = ref([])

const pieOption = computed(() => {
  const data = stats.value?.subjects_stats || []
  return {
    tooltip: { trigger: 'item' },
    legend: { bottom: 0 },
    series: [{
      type: 'pie',
      radius: ['45%', '75%'],
      center: ['50%', '45%'],
      data: data.map(s => ({ name: s.subject_name, value: s.completed_hours })),
      label: { formatter: '{b}\n{d}%' },
      emphasis: { itemStyle: { shadowBlur: 10, shadowOffsetX: 0, shadowColor: 'rgba(0,0,0,.5)' } },
    }],
  }
})

const barOption = computed(() => {
  const data = stats.value?.daily_stats || []
  return {
    tooltip: { trigger: 'axis' },
    grid: { left: 40, right: 20, bottom: 30, top: 10 },
    xAxis: {
      type: 'category',
      data: data.map(d => d.date),
      axisLabel: { rotate: 45, fontSize: 10 },
    },
    yAxis: { type: 'value', name: '小时' },
    series: [{
      type: 'bar',
      data: data.map(d => d.total_hours),
      itemStyle: {
        color: {
          type: 'linear', x: 0, y: 0, x2: 0, y2: 1,
          colorStops: [
            { offset: 0, color: '#409eff' },
            { offset: 1, color: '#a0cfff' },
          ],
        },
      },
      barMaxWidth: 20,
    }],
  }
})

function timelineType(type) {
  const map = { '报名': 'primary', '确认': 'warning', '考试': 'danger', '出分': 'info', '复试': 'success', '录取': 'success' }
  return map[type] || 'info'
}

onMounted(async () => {
  try {
    const [c, s, t] = await Promise.all([
      api.get('/dashboard/countdown'),
      api.get('/dashboard/stats'),
      api.get('/dashboard/timeline'),
    ])
    countdown.value = c.data
    stats.value = s.data
    timelines.value = t.data
  } catch {}
})
</script>

<style scoped>
.top-cards .el-card {
  text-align: center;
}
.card-label {
  font-size: 14px;
  color: #909399;
}
.card-value {
  font-size: 32px;
  font-weight: bold;
  color: #303133;
  margin: 8px 0;
}
.card-value .unit {
  font-size: 16px;
  font-weight: normal;
}
.card-sub {
  font-size: 12px;
  color: #909399;
}
.tip {
  font-size: 14px;
  color: #c0c4cc;
  font-weight: normal;
}
</style>
