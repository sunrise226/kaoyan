<template>
  <div class="profile">
    <el-card>
      <template #header>
        <span>个人信息维护</span>
      </template>
      <el-form ref="formRef" :model="form" label-width="120px" style="max-width:500px">
        <el-form-item label="用户名">
          <el-input :model-value="user?.username" disabled />
        </el-form-item>
        <el-form-item label="邮箱">
          <el-input :model-value="user?.email" disabled />
        </el-form-item>
        <el-form-item label="目标院校">
          <el-input v-model="form.target_school" placeholder="如：清华大学" />
        </el-form-item>
        <el-form-item label="目标专业">
          <el-input v-model="form.target_major" placeholder="如：计算机科学与技术" />
        </el-form-item>
        <el-form-item label="考研日期">
          <el-date-picker
            v-model="form.exam_date"
            type="date"
            placeholder="选择考研日期"
            value-format="YYYY-MM-DD"
            style="width:100%"
          />
        </el-form-item>
        <el-form-item label="备考开始日期">
          <el-date-picker
            v-model="form.prep_start_date"
            type="date"
            placeholder="选择备考开始日期"
            value-format="YYYY-MM-DD"
            style="width:100%"
          />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" :loading="saving" @click="handleSave">保存</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '../api'

const user = ref(null)
const saving = ref(false)
const formRef = ref(null)
const form = reactive({
  target_school: '',
  target_major: '',
  exam_date: '',
  prep_start_date: '',
})

async function fetchUser() {
  const res = await api.get('/users/me')
  user.value = res.data
  form.target_school = res.data.target_school || ''
  form.target_major = res.data.target_major || ''
  form.exam_date = res.data.exam_date || ''
  form.prep_start_date = res.data.prep_start_date || ''
}

async function handleSave() {
  saving.value = true
  try {
    await api.put('/users/me', form)
    ElMessage.success('保存成功')
  } finally {
    saving.value = false
  }
}

onMounted(fetchUser)
</script>
