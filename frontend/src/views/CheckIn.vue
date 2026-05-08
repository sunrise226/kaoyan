<template>
  <div class="checkin">
    <div class="toolbar">
      <h3>每日打卡</h3>
      <el-button type="primary" @click="openDialog()">新增打卡</el-button>
    </div>

    <el-table :data="checkins" border stripe v-loading="loading">
      <el-table-column prop="date" label="日期" width="120" />
      <el-table-column label="科目" width="100">
        <template #default="{ row }">
          <el-tag>{{ getSubjectName(row.subject_id) }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="study_hours" label="学习时长(h)" width="120" />
      <el-table-column prop="note" label="备注" show-overflow-tooltip />
      <el-table-column label="操作" width="100">
        <template #default="{ row }">
          <el-button size="small" type="danger" @click="handleDelete(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialogVisible" title="新增打卡" width="450px" @close="resetForm">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="100px">
        <el-form-item label="科目" prop="subject_id">
          <el-select v-model="form.subject_id" placeholder="请选择科目" style="width:100%">
            <el-option v-for="s in subjects" :key="s.id" :label="s.name" :value="s.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="学习时长" prop="study_hours">
          <el-input-number v-model="form.study_hours" :min="0.5" :max="24" :precision="1" :step="0.5" style="width:100%" />
        </el-form-item>
        <el-form-item label="日期" prop="date">
          <el-date-picker
            v-model="form.date"
            type="date"
            placeholder="选择日期"
            value-format="YYYY-MM-DD"
            style="width:100%"
          />
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="form.note" type="textarea" :rows="2" placeholder="学习内容记录" />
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
const checkins = ref([])
const subjects = ref([])
const dialogVisible = ref(false)
const formRef = ref(null)

const form = reactive({
  subject_id: null,
  study_hours: 2,
  date: new Date().toISOString().slice(0, 10),
  note: '',
})

const rules = {
  subject_id: [{ required: true, message: '请选择科目', trigger: 'change' }],
  study_hours: [{ required: true, message: '请输入学习时长', trigger: 'blur' }],
  date: [{ required: true, message: '请选择日期', trigger: 'change' }],
}

function getSubjectName(id) {
  return subjects.value.find(s => s.id === id)?.name || '未知'
}

async function fetchSubjects() {
  const res = await api.get('/subjects/')
  subjects.value = res.data
}

async function fetchCheckins() {
  loading.value = true
  try {
    const res = await api.get('/checkins/')
    checkins.value = res.data
  } finally {
    loading.value = false
  }
}

function openDialog() {
  form.subject_id = subjects.value[0]?.id || null
  form.study_hours = 2
  form.date = new Date().toISOString().slice(0, 10)
  form.note = ''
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
    await api.post('/checkins/', form)
    ElMessage.success('打卡成功')
    dialogVisible.value = false
    await fetchCheckins()
  } finally {
    submitting.value = false
  }
}

async function handleDelete(id) {
  await ElMessageBox.confirm('确定要删除该打卡记录吗？', '提示', { type: 'warning' })
  await api.delete(`/checkins/${id}`)
  ElMessage.success('删除成功')
  await fetchCheckins()
}

onMounted(async () => {
  await fetchSubjects()
  await fetchCheckins()
})
</script>

<style scoped>
.toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}
.toolbar h3 {
  margin: 0;
}
</style>
