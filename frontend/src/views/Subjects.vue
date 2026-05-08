<template>
  <div class="subjects">
    <div class="toolbar">
      <h3>科目管理</h3>
      <el-button type="primary" @click="openDialog()">添加科目</el-button>
    </div>

    <el-table :data="subjects" border stripe v-loading="loading">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="科目名称" />
      <el-table-column prop="target_hours" label="目标学时(h)" />
      <el-table-column label="创建时间" width="180">
        <template #default="{ row }">
          {{ new Date(row.created_at).toLocaleDateString('zh-CN') }}
        </template>
      </el-table-column>
      <el-table-column label="操作" width="180">
        <template #default="{ row }">
          <el-button size="small" @click="openDialog(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="handleDelete(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog
      v-model="dialogVisible"
      :title="editing ? '编辑科目' : '添加科目'"
      width="450px"
      @close="resetForm"
    >
      <el-form ref="formRef" :model="form" :rules="rules" label-width="100px">
        <el-form-item label="科目名称" prop="name">
          <el-input v-model="form.name" placeholder="如：政治、英语、数学" />
        </el-form-item>
        <el-form-item label="目标学时" prop="target_hours">
          <el-input-number v-model="form.target_hours" :min="0" :precision="1" style="width:100%" />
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
const subjects = ref([])
const dialogVisible = ref(false)
const editing = ref(null)
const formRef = ref(null)
const form = reactive({ name: '', target_hours: 0 })
const rules = {
  name: [{ required: true, message: '请输入科目名称', trigger: 'blur' }],
  target_hours: [{ required: true, message: '请输入目标学时', trigger: 'blur' }],
}

async function fetchSubjects() {
  loading.value = true
  try {
    const res = await api.get('/subjects/')
    subjects.value = res.data
  } finally {
    loading.value = false
  }
}

function openDialog(row) {
  if (row) {
    editing.value = row
    form.name = row.name
    form.target_hours = row.target_hours
  } else {
    editing.value = null
    form.name = ''
    form.target_hours = 0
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
      await api.put(`/subjects/${editing.value.id}`, form)
      ElMessage.success('修改成功')
    } else {
      await api.post('/subjects/', form)
      ElMessage.success('添加成功')
    }
    dialogVisible.value = false
    await fetchSubjects()
  } finally {
    submitting.value = false
  }
}

async function handleDelete(id) {
  await ElMessageBox.confirm('确定要删除该科目吗？', '提示', { type: 'warning' })
  await api.delete(`/subjects/${id}`)
  ElMessage.success('删除成功')
  await fetchSubjects()
}

onMounted(fetchSubjects)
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
