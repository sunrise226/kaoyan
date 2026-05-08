<template>
  <div class="plans">
    <div class="toolbar">
      <h3>计划管理</h3>
      <div class="toolbar-right">
        <el-select v-model="filterPhase" placeholder="选择阶段" clearable style="width:140px;margin-right:10px" @change="fetchPlans">
          <el-option label="基础阶段" value="基础" />
          <el-option label="强化阶段" value="强化" />
          <el-option label="冲刺阶段" value="冲刺" />
        </el-select>
        <el-date-picker
          v-model="filterDate"
          type="date"
          placeholder="选择日期"
          clearable
          style="width:160px;margin-right:10px"
          value-format="YYYY-MM-DD"
          @change="fetchPlans"
        />
        <el-button type="primary" @click="openDialog()">新增计划</el-button>
      </div>
    </div>

    <el-table :data="plans" border stripe v-loading="loading">
      <el-table-column prop="title" label="标题" />
      <el-table-column label="科目" width="100">
        <template #default="{ row }">
          <el-tag size="small">{{ getSubjectName(row.subject_id) }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="phase" label="阶段" width="100">
        <template #default="{ row }">
          <el-tag :type="phaseTag(row.phase)" size="small">{{ row.phase }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="plan_date" label="日期" width="120" />
      <el-table-column label="状态" width="100">
        <template #default="{ row }">
          <el-switch
            :model-value="row.is_completed"
            @change="toggleComplete(row)"
            active-text="完成"
            inactive-text="未完成"
          />
        </template>
      </el-table-column>
      <el-table-column prop="description" label="描述" show-overflow-tooltip />
      <el-table-column label="操作" width="180">
        <template #default="{ row }">
          <el-button size="small" @click="openDialog(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="handleDelete(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-pagination
      v-if="total > pageSize"
      :total="total"
      :page-size="pageSize"
      :current-page="currentPage"
      layout="total, prev, pager, next"
      style="margin-top:16px;justify-content:center"
      @current-change="(p) => { currentPage = p; fetchPlans() }"
    />

    <el-dialog
      v-model="dialogVisible"
      :title="editing ? '编辑计划' : '新增计划'"
      width="500px"
      @close="resetForm"
    >
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
        <el-form-item label="标题" prop="title">
          <el-input v-model="form.title" placeholder="计划标题" />
        </el-form-item>
        <el-form-item label="科目" prop="subject_id">
          <el-select v-model="form.subject_id" placeholder="请选择科目" style="width:100%">
            <el-option v-for="s in subjects" :key="s.id" :label="s.name" :value="s.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="阶段" prop="phase">
          <el-select v-model="form.phase" style="width:100%">
            <el-option label="基础阶段" value="基础" />
            <el-option label="强化阶段" value="强化" />
            <el-option label="冲刺阶段" value="冲刺" />
          </el-select>
        </el-form-item>
        <el-form-item label="日期" prop="plan_date">
          <el-date-picker
            v-model="form.plan_date"
            type="date"
            placeholder="选择日期"
            value-format="YYYY-MM-DD"
            style="width:100%"
          />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="form.description" type="textarea" :rows="3" placeholder="计划详细描述" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="submitting" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '../api'

const loading = ref(false)
const submitting = ref(false)
const plans = ref([])
const subjects = ref([])
const dialogVisible = ref(false)
const editing = ref(null)
const formRef = ref(null)
const filterPhase = ref('')
const filterDate = ref('')
const currentPage = ref(1)
const total = ref(0)
const pageSize = 10

const form = reactive({
  title: '',
  subject_id: null,
  phase: '基础',
  plan_date: '',
  description: '',
})

const rules = {
  title: [{ required: true, message: '请输入标题', trigger: 'blur' }],
  subject_id: [{ required: true, message: '请选择科目', trigger: 'change' }],
  phase: [{ required: true, message: '请选择阶段', trigger: 'change' }],
  plan_date: [{ required: true, message: '请选择日期', trigger: 'change' }],
}

function getSubjectName(id) {
  return subjects.value.find(s => s.id === id)?.name || '未知'
}

function phaseTag(phase) {
  return { '基础': '', '强化': 'warning', '冲刺': 'danger' }[phase] || ''
}

async function fetchSubjects() {
  const res = await api.get('/subjects/')
  subjects.value = res.data
}

async function fetchPlans() {
  loading.value = true
  try {
    const params = {}
    if (filterPhase.value) params.phase = filterPhase.value
    if (filterDate.value) params.plan_date = filterDate.value
    const res = await api.get('/plans/', { params })
    plans.value = res.data
    total.value = res.data.length
  } finally {
    loading.value = false
  }
}

async function toggleComplete(row) {
  await api.patch(`/plans/${row.id}/complete`)
  row.is_completed = !row.is_completed
  ElMessage.success(row.is_completed ? '已标记完成' : '已取消完成')
}

function openDialog(row) {
  if (row) {
    editing.value = row
    form.title = row.title
    form.subject_id = row.subject_id
    form.phase = row.phase
    form.plan_date = row.plan_date
    form.description = row.description || ''
  } else {
    editing.value = null
    form.title = ''
    form.subject_id = null
    form.phase = '基础'
    form.plan_date = ''
    form.description = ''
  }
  dialogVisible.value = true
}

function resetForm() {
  formRef.value?.resetFields()
}

async function handleSubmit() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  submitting.value = true
  try {
    if (editing.value) {
      await api.put(`/plans/${editing.value.id}`, form)
      ElMessage.success('修改成功')
    } else {
      await api.post('/plans/', form)
      ElMessage.success('添加成功')
    }
    dialogVisible.value = false
    await fetchPlans()
  } finally {
    submitting.value = false
  }
}

async function handleDelete(id) {
  await ElMessageBox.confirm('确定要删除该计划吗？', '提示', { type: 'warning' })
  await api.delete(`/plans/${id}`)
  ElMessage.success('删除成功')
  await fetchPlans()
}

onMounted(async () => {
  await fetchSubjects()
  await fetchPlans()
})
</script>

<style scoped>
.toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
  flex-wrap: wrap;
  gap: 10px;
}
.toolbar h3 {
  margin: 0;
}
.toolbar-right {
  display: flex;
  align-items: center;
}
</style>
