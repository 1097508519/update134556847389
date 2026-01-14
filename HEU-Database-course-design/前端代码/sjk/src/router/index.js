import Vue from 'vue'
import VueRouter from 'vue-router'
import LogRes from '@/components/MyLogReg'
import AdminManage from '@/components/AdminManage'
import BandManage from '@/components/BandManage'
import FanManage from '@/components/FanManage'

Vue.use(VueRouter)

export default new VueRouter({
    mode:'history',
    routes: [
        {
            path:'/',
            redirect:'/login'
        },
        {
            path: '/login',
            component: LogRes,
            meta: {
                title: "登录"
            },
        },
        {
            path: '/admin',
            component: AdminManage,
            meta: {
                title: "管理员界面"
            }
        },
        {
            path: '/band',
            component: BandManage,
            meta: {
                title: "乐队用户界面"
            }
        },
        {
            path: '/fan',
            component: FanManage,
            meta: {
                title: "歌迷用户界面"
            }
        },
    ]
})