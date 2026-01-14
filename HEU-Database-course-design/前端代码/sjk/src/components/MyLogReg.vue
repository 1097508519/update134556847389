<template>
    <div class="container">
        <div class="login_box">
            <div class="head">
                乐队数据库系统
            </div>
            <!-- 登录表单 -->
            <el-form label-width="0" class="login_form" :model="login_form" :rules="login_rules" ref="login_form">
                <!-- 用户名或手机号 -->
                <el-form-item prop="username">
                    <el-input v-model="login_form.username" spellcheck="false" placeholder="用户名">
                    </el-input>
                </el-form-item>
                <!-- 密码 -->
                <el-form-item prop="password">
                    <el-input v-model="login_form.password" show-password spellcheck="false" placeholder="密码">
                    </el-input>
                </el-form-item>
                <!-- 登录按钮 -->
                <el-form-item class="btns">
                    <el-button type="primary" @click="llogin()">登录</el-button>
                </el-form-item>
            </el-form>
        </div>
    </div>
</template>

<script>
export default {
    name: 'MyLogin',
    data() {
        return {
            login_form: {
                username: '',
                password: '',
            },
            login_rules: {
                username: [
                    { required: true, message: '请输入用户名', trigger: 'blur' }],
                password: [
                    { required: true, message: '请输入密码', trigger: 'blur' }]
            },
        }
    },
    methods: {
        llogin() {
            this.$refs.login_form.validate(valid => {
                if (!valid)
                    return;
                else
                    this.login();
            })
        },
        async login() {
            this.$axios.post("/api/user/login", {
                username: this.login_form.username,
                password: this.login_form.password
            }).then((res) => {
                if (res.data.code != 200) {
                    return this.$message({
                        message: res.data.msg,
                        type: 'error'
                    })
                } else {
                    this.$message({
                        message: '登录成功',
                        type: 'success'
                    })

                    window.localStorage.setItem("token", res.data.token);
                    window.localStorage.setItem("role", res.data.role);
                    window.localStorage.setItem("user_id", res.data.user_id);
                    if (res.data.band_id) {
                        window.localStorage.setItem("band_id", res.data.band_id);
                    }
                    if (res.data.fan_id) {
                        window.localStorage.setItem("fan_id", res.data.fan_id);
                    }

                    // 根据角色跳转
                    const role = res.data.role;
                    if (role === 'admin') {
                        this.$router.push('/admin')
                    } else if (role === 'band') {
                        this.$router.push('/band')
                    } else if (role === 'fan') {
                        this.$router.push('/fan')
                    } else {
                        this.$message({
                            message: '未知角色',
                            type: 'error'
                        })
                    }
                }
            }).catch(() => {
                this.$message({
                    message: "网络故障",
                    type: 'error'
                })
            })
        },
    }
}
</script>

<style lang="less" scoped>
.container {
    background-color: #2b4b6b;
    height: 100%;
    width: 100%;
}

.head {
    text-align: center;
    height: 50px;
    line-height: 50px;
    font-size: larger;
    color: #333;
    font-weight: bold;
}

.login_box {
    height: 320px;
    width: 450px;
    background-color: white;
    border-radius: 3px;
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    padding: 20px;
}

.login_form {
    margin-top: 20px;
}

.el-form-item {
    width: 100%;
    margin-bottom: 20px;
}

.btns {
    text-align: center;
    margin-top: 30px;
}
</style>
