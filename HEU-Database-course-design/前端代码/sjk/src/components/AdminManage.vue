<template>
    <div>
        <div class="header">
            <span>乐队数据库系统 - 管理员界面</span>
            <el-button type="danger" size="small" style="float: right; margin-right: 20px;" @click="logout">退出登录</el-button>
        </div>
        <div class="body">
            <div class="liner">
                <el-menu default-active="1" class="el-menu-vertical-demo" background-color="#545c64" text-color="#fff"
                    active-text-color="#ffd04b" @select="handleselect">
                    <el-menu-item index="1">
                        <i class="el-icon-s-custom"></i>
                        <span slot="title">乐队管理</span>
                    </el-menu-item>
                    <el-menu-item index="2">
                        <i class="el-icon-user"></i>
                        <span slot="title">成员管理</span>
                    </el-menu-item>
                    <el-menu-item index="3">
                        <i class="el-icon-folder"></i>
                        <span slot="title">专辑管理</span>
                    </el-menu-item>
                    <el-menu-item index="4">
                        <i class="el-icon-headset"></i>
                        <span slot="title">歌曲管理</span>
                    </el-menu-item>
                    <el-menu-item index="5">
                        <i class="el-icon-microphone"></i>
                        <span slot="title">演唱会管理</span>
                    </el-menu-item>
                    <el-menu-item index="6">
                        <i class="el-icon-star-on"></i>
                        <span slot="title">歌迷管理</span>
                    </el-menu-item>
                </el-menu>
            </div>
            <div class="main">
                <!-- 乐队管理 -->
                <div v-show="active == 1">
                    <el-button type="primary" @click="showAddBandDialog">添加乐队</el-button>
                    <el-table :data="bandList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="band_id" label="ID" width="80"></el-table-column>
                        <el-table-column prop="band_name" label="乐队名称"></el-table-column>
                        <el-table-column prop="establish_data" label="成立时间" width="120"></el-table-column>
                        <el-table-column prop="member_count" label="成员数" width="100"></el-table-column>
                        <el-table-column label="操作" width="200">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="editBand(scope.row)">编辑</el-button>
                                <el-button size="mini" type="danger" @click="deleteBand(scope.row)">删除</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 成员管理 -->
                <div v-show="active == 2">
                    <el-button type="primary" @click="showAddMemberDialog">添加成员</el-button>
                    <el-table :data="memberList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="member_id" label="ID" width="80"></el-table-column>
                        <el-table-column prop="member_name" label="姓名"></el-table-column>
                        <el-table-column prop="gender" label="性别" width="80"></el-table-column>
                        <el-table-column prop="age" label="年龄" width="80"></el-table-column>
                        <el-table-column prop="role" label="角色"></el-table-column>
                        <el-table-column prop="band_id" label="乐队ID" width="100"></el-table-column>
                        <el-table-column label="操作" width="200">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="editMember(scope.row)">编辑</el-button>
                                <el-button size="mini" type="danger" @click="deleteMember(scope.row)">删除</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 专辑管理 -->
                <div v-show="active == 3">
                    <el-button type="primary" @click="showAddAlbumDialog">添加专辑</el-button>
                    <el-table :data="albumList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="album_id" label="ID" width="80"></el-table-column>
                        <el-table-column prop="album_name" label="专辑名称"></el-table-column>
                        <el-table-column prop="publish_date" label="发布时间" width="120"></el-table-column>
                        <el-table-column prop="band_id" label="乐队ID" width="100"></el-table-column>
                        <el-table-column prop="avg_score" label="平均分" width="100"></el-table-column>
                        <el-table-column label="操作" width="200">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="editAlbum(scope.row)">编辑</el-button>
                                <el-button size="mini" type="danger" @click="deleteAlbum(scope.row)">删除</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 歌曲管理 -->
                <div v-show="active == 4">
                    <el-button type="primary" @click="showAddSongDialog">添加歌曲</el-button>
                    <el-table :data="songList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="song_id" label="ID" width="80"></el-table-column>
                        <el-table-column prop="song_name" label="歌曲名称"></el-table-column>
                        <el-table-column prop="song_writer" label="作词/作曲"></el-table-column>
                        <el-table-column prop="album_id" label="专辑ID" width="100"></el-table-column>
                        <el-table-column label="操作" width="200">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="editSong(scope.row)">编辑</el-button>
                                <el-button size="mini" type="danger" @click="deleteSong(scope.row)">删除</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 演唱会管理 -->
                <div v-show="active == 5">
                    <el-button type="primary" @click="showAddConcertDialog">添加演唱会</el-button>
                    <el-table :data="concertList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="concert_id" label="ID" width="80"></el-table-column>
                        <el-table-column prop="concert_name" label="演唱会名称"></el-table-column>
                        <el-table-column prop="hold_date" label="举办时间" width="180"></el-table-column>
                        <el-table-column prop="location" label="地点"></el-table-column>
                        <el-table-column prop="band_id" label="乐队ID" width="100"></el-table-column>
                        <el-table-column label="操作" width="200">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="editConcert(scope.row)">编辑</el-button>
                                <el-button size="mini" type="danger" @click="deleteConcert(scope.row)">删除</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 歌迷管理 -->
                <div v-show="active == 6">
                    <el-button type="primary" @click="showAddFanDialog">添加歌迷</el-button>
                    <el-table :data="fanList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="fan_id" label="ID" width="80"></el-table-column>
                        <el-table-column prop="fan_name" label="姓名"></el-table-column>
                        <el-table-column prop="gender" label="性别" width="80"></el-table-column>
                        <el-table-column prop="age" label="年龄" width="80"></el-table-column>
                        <el-table-column prop="occupation" label="职业"></el-table-column>
                        <el-table-column prop="education" label="学历"></el-table-column>
                        <el-table-column label="操作" width="200">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="editFan(scope.row)">编辑</el-button>
                                <el-button size="mini" type="danger" @click="deleteFan(scope.row)">删除</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>
            </div>
        </div>

        <!-- 添加/编辑乐队对话框 -->
        <el-dialog :title="isEditBand ? '编辑乐队' : '添加乐队'" :visible.sync="bandDialogVisible" width="500px">
            <el-form :model="bandForm" label-width="100px">
                <el-form-item label="乐队名称">
                    <el-input v-model="bandForm.band_name"></el-input>
                </el-form-item>
                <el-form-item label="成立时间">
                    <el-date-picker v-model="bandForm.establish_data" type="date" placeholder="选择日期"></el-date-picker>
                </el-form-item>
                <el-form-item label="乐队介绍">
                    <el-input type="textarea" v-model="bandForm.band_intro" :rows="4" placeholder="请输入乐队介绍"></el-input>
                </el-form-item>
                <el-form-item label="队长ID">
                    <el-input-number v-model="bandForm.captain_id" :min="1" placeholder="请输入队长ID"></el-input-number>
                </el-form-item>
            </el-form>
            <div slot="footer">
                <el-button @click="bandDialogVisible = false">取消</el-button>
                <el-button type="primary" @click="saveBand">确定</el-button>
            </div>
        </el-dialog>

        <!-- 添加/编辑成员对话框 -->
        <el-dialog :title="isEditMember ? '编辑成员' : '添加成员'" :visible.sync="memberDialogVisible" width="600px">
            <el-form :model="memberForm" label-width="100px">
                <el-form-item label="成员姓名">
                    <el-input v-model="memberForm.member_name"></el-input>
                </el-form-item>
                <el-form-item label="性别">
                    <el-select v-model="memberForm.gender" placeholder="请选择性别">
                        <el-option label="男" value="男"></el-option>
                        <el-option label="女" value="女"></el-option>
                    </el-select>
                </el-form-item>
                <el-form-item label="年龄">
                    <el-input-number v-model="memberForm.age" :min="1" :max="150" placeholder="请输入年龄"></el-input-number>
                </el-form-item>
                <el-form-item label="角色">
                    <el-input v-model="memberForm.role" placeholder="请输入角色，如：主唱、吉他手、鼓手等"></el-input>
                </el-form-item>
                <el-form-item label="加入时间">
                    <el-date-picker v-model="memberForm.join_date" type="datetime" placeholder="选择日期时间"></el-date-picker>
                </el-form-item>
                <el-form-item label="离开时间">
                    <el-date-picker v-model="memberForm.leave_date" type="datetime" placeholder="选择日期时间（可选）"></el-date-picker>
                </el-form-item>
                <el-form-item label="乐队ID">
                    <el-input-number v-model="memberForm.band_id" :min="1" placeholder="请输入乐队ID"></el-input-number>
                </el-form-item>
            </el-form>
            <div slot="footer">
                <el-button @click="memberDialogVisible = false">取消</el-button>
                <el-button type="primary" @click="saveMember">确定</el-button>
            </div>
        </el-dialog>

        <!-- 添加/编辑专辑对话框 -->
        <el-dialog :title="isEditAlbum ? '编辑专辑' : '添加专辑'" :visible.sync="albumDialogVisible" width="600px">
            <el-form :model="albumForm" label-width="100px">
                <el-form-item label="专辑名称">
                    <el-input v-model="albumForm.album_name"></el-input>
                </el-form-item>
                <el-form-item label="发布时间">
                    <el-date-picker v-model="albumForm.publish_date" type="date" placeholder="选择日期"></el-date-picker>
                </el-form-item>
                <el-form-item label="专辑介绍">
                    <el-input type="textarea" v-model="albumForm.album_intro" :rows="4" placeholder="请输入专辑介绍"></el-input>
                </el-form-item>
                <el-form-item label="乐队ID">
                    <el-input-number v-model="albumForm.band_id" :min="1" placeholder="请输入乐队ID"></el-input-number>
                </el-form-item>
            </el-form>
            <div slot="footer">
                <el-button @click="albumDialogVisible = false">取消</el-button>
                <el-button type="primary" @click="saveAlbum">确定</el-button>
            </div>
        </el-dialog>

        <!-- 添加/编辑歌曲对话框 -->
        <el-dialog :title="isEditSong ? '编辑歌曲' : '添加歌曲'" :visible.sync="songDialogVisible" width="600px">
            <el-form :model="songForm" label-width="100px">
                <el-form-item label="歌曲名称">
                    <el-input v-model="songForm.song_name"></el-input>
                </el-form-item>
                <el-form-item label="作词/作曲">
                    <el-input v-model="songForm.song_writer" placeholder="请输入作词/作曲"></el-input>
                </el-form-item>
                <el-form-item label="所属专辑">
                    <el-select v-model="songForm.album_id" placeholder="请选择专辑" filterable style="width: 100%;">
                        <el-option
                            v-for="album in albumListForSong"
                            :key="album.album_id"
                            :label="album.album_name"
                            :value="album.album_id">
                        </el-option>
                    </el-select>
                </el-form-item>
            </el-form>
            <div slot="footer">
                <el-button @click="songDialogVisible = false">取消</el-button>
                <el-button type="primary" @click="saveSong">确定</el-button>
            </div>
        </el-dialog>

        <!-- 添加/编辑演唱会对话框 -->
        <el-dialog :title="isEditConcert ? '编辑演唱会' : '添加演唱会'" :visible.sync="concertDialogVisible" width="600px">
            <el-form :model="concertForm" label-width="100px">
                <el-form-item label="演唱会名称">
                    <el-input v-model="concertForm.concert_name"></el-input>
                </el-form-item>
                <el-form-item label="举办时间">
                    <el-date-picker v-model="concertForm.hold_date" type="datetime" placeholder="选择日期时间"></el-date-picker>
                </el-form-item>
                <el-form-item label="举办地点">
                    <el-input v-model="concertForm.location" placeholder="请输入举办地点"></el-input>
                </el-form-item>
                <el-form-item label="乐队ID">
                    <el-input-number v-model="concertForm.band_id" :min="1" placeholder="请输入乐队ID"></el-input-number>
                </el-form-item>
            </el-form>
            <div slot="footer">
                <el-button @click="concertDialogVisible = false">取消</el-button>
                <el-button type="primary" @click="saveConcert">确定</el-button>
            </div>
        </el-dialog>

        <!-- 添加/编辑歌迷对话框 -->
        <el-dialog :title="isEditFan ? '编辑歌迷' : '添加歌迷'" :visible.sync="fanDialogVisible" width="600px">
            <el-form :model="fanForm" label-width="100px">
                <el-form-item label="姓名">
                    <el-input v-model="fanForm.fan_name"></el-input>
                </el-form-item>
                <el-form-item label="性别">
                    <el-select v-model="fanForm.gender" placeholder="请选择性别">
                        <el-option label="男" value="男"></el-option>
                        <el-option label="女" value="女"></el-option>
                    </el-select>
                </el-form-item>
                <el-form-item label="年龄">
                    <el-input-number v-model="fanForm.age" :min="1" :max="150" placeholder="请输入年龄"></el-input-number>
                </el-form-item>
                <el-form-item label="职业">
                    <el-input v-model="fanForm.occupation" placeholder="请输入职业"></el-input>
                </el-form-item>
                <el-form-item label="学历">
                    <el-input v-model="fanForm.education" placeholder="请输入学历，如：高中、大学、硕士等"></el-input>
                </el-form-item>
            </el-form>
            <div slot="footer">
                <el-button @click="fanDialogVisible = false">取消</el-button>
                <el-button type="primary" @click="saveFan">确定</el-button>
            </div>
        </el-dialog>
    </div>
</template>

<script>
export default {
    name: 'AdminManage',
    data() {
        return {
            active: '1',
            bandList: [],
            memberList: [],
            albumList: [],
            songList: [],
            concertList: [],
            fanList: [],
            dialogVisible: false,
            dialogTitle: '',
            formData: {},
            // 乐队对话框
            bandDialogVisible: false,
            bandForm: {
                band_id: null,
                band_name: '',
                establish_data: '',
                band_intro: '',
                captain_id: null
            },
            isEditBand: false,
            // 成员对话框
            memberDialogVisible: false,
            memberForm: {
                member_id: null,
                member_name: '',
                gender: '',
                age: null,
                role: '',
                join_date: '',
                leave_date: '',
                band_id: null
            },
            isEditMember: false,
            // 专辑对话框
            albumDialogVisible: false,
            albumForm: {
                album_id: null,
                album_name: '',
                publish_date: '',
                album_intro: '',
                band_id: null
            },
            isEditAlbum: false,
            // 歌曲对话框
            songDialogVisible: false,
            songForm: {
                song_id: null,
                song_name: '',
                song_writer: '',
                album_id: null
            },
            isEditSong: false,
            // 用于歌曲对话框的专辑列表（用于下拉选择）
            albumListForSong: [],
            // 演唱会对话框
            concertDialogVisible: false,
            concertForm: {
                concert_id: null,
                concert_name: '',
                hold_date: '',
                location: '',
                band_id: null
            },
            isEditConcert: false,
            // 歌迷对话框
            fanDialogVisible: false,
            fanForm: {
                fan_id: null,
                fan_name: '',
                gender: '',
                age: null,
                occupation: '',
                education: ''
            },
            isEditFan: false
        }
    },
    mounted() {
        this.loadBandList();
    },
    methods: {
        handleselect(key) {
            this.active = key;
            if (key == '1') this.loadBandList();
            else if (key == '2') this.loadMemberList();
            else if (key == '3') this.loadAlbumList();
            else if (key == '4') this.loadSongList();
            else if (key == '5') this.loadConcertList();
            else if (key == '6') this.loadFanList();
        },
        loadBandList() {
            this.$axios.get('/api/admin/band', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.bandList = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        loadMemberList() {
            this.$axios.get('/api/admin/member', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.memberList = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        loadAlbumList() {
            this.$axios.get('/api/admin/album', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.albumList = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        loadSongList() {
            this.$axios.get('/api/admin/song', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.songList = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        loadConcertList() {
            this.$axios.get('/api/admin/concert', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.concertList = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        loadFanList() {
            this.$axios.get('/api/admin/fan', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.fanList = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        showAddBandDialog() {
            this.isEditBand = false;
            this.bandForm = {
                band_id: null,
                band_name: '',
                establish_data: '',
                band_intro: '',
                captain_id: null
            };
            this.bandDialogVisible = true;
        },
        editBand(row) {
            this.isEditBand = true;
            let establishDate = row.establish_data || '';
            if (establishDate && typeof establishDate === 'string') {
                establishDate = establishDate.includes(' ') ? establishDate.split(' ')[0] : establishDate;
            }
            this.bandForm = {
                band_id: row.band_id,
                band_name: row.band_name,
                establish_data: establishDate,
                band_intro: row.band_intro || '',
                captain_id: row.captain_id
            };
            this.bandDialogVisible = true;
        },
        saveBand() {
            // 验证必填字段
            if (!this.bandForm.band_name || !this.bandForm.band_name.trim()) {
                this.$message.warning('请输入乐队名称');
                return;
            }
            if (!this.bandForm.establish_data) {
                this.$message.warning('请选择成立时间');
                return;
            }
            if (!this.bandForm.captain_id) {
                this.$message.warning('请输入队长ID');
                return;
            }
            
            const formData = {
                band_name: this.bandForm.band_name.trim(),
                establish_data: this.formatDate(this.bandForm.establish_data),
                band_intro: this.bandForm.band_intro || '',
                captain_id: parseInt(this.bandForm.captain_id)
            };
            
            if (this.isEditBand) {
                // 编辑模式
                formData.band_id = this.bandForm.band_id;
                this.$axios.put('/api/admin/band', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('修改成功');
                        this.bandDialogVisible = false;
                        this.loadBandList();
                    } else {
                        this.$message.error(res.data.msg || '修改失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            } else {
                // 添加模式
                this.$axios.post('/api/admin/band', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('添加成功');
                        this.bandDialogVisible = false;
                        this.loadBandList();
                    } else {
                        this.$message.error(res.data.msg || '添加失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            }
        },
        formatDate(date) {
            if (!date) return null;
            if (typeof date === 'string') {
                return date.includes(' ') ? date.split(' ')[0] : date;
            }
            const d = new Date(date);
            const year = d.getFullYear();
            const month = String(d.getMonth() + 1).padStart(2, '0');
            const day = String(d.getDate()).padStart(2, '0');
            return `${year}-${month}-${day}`;
        },
        deleteBand(row) {
            this.$confirm('确定删除该乐队吗？', '提示', {
                type: 'warning'
            }).then(() => {
                this.$axios.delete('/api/admin/band', {
                    headers: { token: localStorage.getItem('token') },
                    data: { band_id: row.band_id }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('删除成功');
                        this.loadBandList();
                    }
                });
            });
        },
        showAddMemberDialog() {
            this.isEditMember = false;
            this.memberForm = {
                member_id: null,
                member_name: '',
                gender: '',
                age: null,
                role: '',
                join_date: '',
                leave_date: '',
                band_id: null
            };
            this.memberDialogVisible = true;
        },
        editMember(row) {
            this.isEditMember = true;
            // 处理日期时间格式，转换为 Date 对象供日期时间选择器使用
            let joinDate = row.join_date || '';
            let leaveDate = row.leave_date || '';
            if (joinDate && typeof joinDate === 'string') {
                // 将字符串格式的日期时间转换为 Date 对象
                joinDate = new Date(joinDate.replace(' ', 'T'));
            }
            if (leaveDate && typeof leaveDate === 'string') {
                leaveDate = new Date(leaveDate.replace(' ', 'T'));
            } else if (!leaveDate) {
                leaveDate = null;
            }
            this.memberForm = {
                member_id: row.member_id,
                member_name: row.member_name,
                gender: row.gender || '',
                age: row.age,
                role: row.role || '',
                join_date: joinDate,
                leave_date: leaveDate,
                band_id: row.band_id
            };
            this.memberDialogVisible = true;
        },
        saveMember() {
            // 验证必填字段
            if (!this.memberForm.member_name || !this.memberForm.member_name.trim()) {
                this.$message.warning('请输入成员姓名');
                return;
            }
            if (!this.memberForm.gender) {
                this.$message.warning('请选择性别');
                return;
            }
            if (!this.memberForm.join_date) {
                this.$message.warning('请选择加入时间');
                return;
            }
            if (!this.memberForm.band_id) {
                this.$message.warning('请输入乐队ID');
                return;
            }
            
            const formData = {
                member_name: this.memberForm.member_name.trim(),
                gender: this.memberForm.gender,
                age: this.memberForm.age ? parseInt(this.memberForm.age) : null,
                role: this.memberForm.role || '',
                join_date: this.formatDateTime(this.memberForm.join_date),
                leave_date: this.memberForm.leave_date ? this.formatDateTime(this.memberForm.leave_date) : null,
                band_id: parseInt(this.memberForm.band_id)
            };
            
            if (this.isEditMember) {
                // 编辑模式
                formData.member_id = this.memberForm.member_id;
                this.$axios.put('/api/admin/member', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('修改成功');
                        this.memberDialogVisible = false;
                        this.loadMemberList();
                    } else {
                        this.$message.error(res.data.msg || '修改失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            } else {
                // 添加模式
                this.$axios.post('/api/admin/member', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('添加成功');
                        this.memberDialogVisible = false;
                        this.loadMemberList();
                    } else {
                        this.$message.error(res.data.msg || '添加失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            }
        },
        formatDateTime(dateTime) {
            if (!dateTime) return null;
            if (typeof dateTime === 'string') {
                // 如果是字符串，转换为标准格式
                return dateTime.replace('T', ' ').substring(0, 19);
            }
            const d = new Date(dateTime);
            const year = d.getFullYear();
            const month = String(d.getMonth() + 1).padStart(2, '0');
            const day = String(d.getDate()).padStart(2, '0');
            const hours = String(d.getHours()).padStart(2, '0');
            const minutes = String(d.getMinutes()).padStart(2, '0');
            const seconds = String(d.getSeconds()).padStart(2, '0');
            return `${year}-${month}-${day} ${hours}:${minutes}:${seconds}`;
        },
        deleteMember(row) {
            this.$axios.delete('/api/admin/member', {
                headers: { token: localStorage.getItem('token') },
                data: { member_id: row.member_id }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('删除成功');
                    this.loadMemberList();
                }
            });
        },
        showAddAlbumDialog() {
            this.isEditAlbum = false;
            this.albumForm = {
                album_id: null,
                album_name: '',
                publish_date: '',
                album_intro: '',
                band_id: null
            };
            this.albumDialogVisible = true;
        },
        editAlbum(row) {
            this.isEditAlbum = true;
            // 处理日期格式，确保能正确显示在日期选择器中
            let publishDate = row.publish_date || '';
            if (publishDate && typeof publishDate === 'string') {
                publishDate = publishDate.includes(' ') ? publishDate.split(' ')[0] : publishDate;
            }
            this.albumForm = {
                album_id: row.album_id,
                album_name: row.album_name,
                publish_date: publishDate,
                album_intro: row.album_intro || '',
                band_id: row.band_id
            };
            this.albumDialogVisible = true;
        },
        saveAlbum() {
            // 验证必填字段
            if (!this.albumForm.album_name || !this.albumForm.album_name.trim()) {
                this.$message.warning('请输入专辑名称');
                return;
            }
            if (!this.albumForm.publish_date) {
                this.$message.warning('请选择发布时间');
                return;
            }
            if (!this.albumForm.band_id) {
                this.$message.warning('请输入乐队ID');
                return;
            }
            
            const formData = {
                album_name: this.albumForm.album_name.trim(),
                publish_date: this.formatDate(this.albumForm.publish_date),
                album_intro: this.albumForm.album_intro || '',
                band_id: parseInt(this.albumForm.band_id)
            };
            
            if (this.isEditAlbum) {
                // 编辑模式
                formData.album_id = this.albumForm.album_id;
                this.$axios.put('/api/admin/album', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('修改成功');
                        this.albumDialogVisible = false;
                        this.loadAlbumList();
                    } else {
                        this.$message.error(res.data.msg || '修改失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            } else {
                // 添加模式
                this.$axios.post('/api/admin/album', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('添加成功');
                        this.albumDialogVisible = false;
                        this.loadAlbumList();
                    } else {
                        this.$message.error(res.data.msg || '添加失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            }
        },
        deleteAlbum(row) {
            this.$axios.delete('/api/admin/album', {
                headers: { token: localStorage.getItem('token') },
                data: { album_id: row.album_id }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('删除成功');
                    this.loadAlbumList();
                }
            });
        },
        showAddSongDialog() {
            this.isEditSong = false;
            this.songForm = {
                song_id: null,
                song_name: '',
                song_writer: '',
                album_id: null
            };
            // 加载专辑列表供选择
            this.loadAlbumListForSong();
            this.songDialogVisible = true;
        },
        editSong(row) {
            this.isEditSong = true;
            this.songForm = {
                song_id: row.song_id,
                song_name: row.song_name,
                song_writer: row.song_writer || '',
                album_id: row.album_id
            };
            // 加载专辑列表供选择
            this.loadAlbumListForSong();
            this.songDialogVisible = true;
        },
        loadAlbumListForSong() {
            // 加载所有专辑供选择
            this.$axios.get('/api/admin/album', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.albumListForSong = res.data.data || [];
                } else {
                    this.albumListForSong = [];
                    this.$message.warning('加载专辑列表失败');
                }
            }).catch(err => {
                this.albumListForSong = [];
                console.error('加载专辑列表失败:', err);
            });
        },
        saveSong() {
            // 验证必填字段
            if (!this.songForm.song_name || !this.songForm.song_name.trim()) {
                this.$message.warning('请输入歌曲名称');
                return;
            }
            if (!this.songForm.album_id) {
                this.$message.warning('请选择所属专辑');
                return;
            }
            
            const formData = {
                song_name: this.songForm.song_name.trim(),
                song_writer: this.songForm.song_writer || '',
                album_id: parseInt(this.songForm.album_id)
            };
            
            if (this.isEditSong) {
                // 编辑模式
                formData.song_id = this.songForm.song_id;
                this.$axios.put('/api/admin/song', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('修改成功');
                        this.songDialogVisible = false;
                        this.loadSongList();
                    } else {
                        this.$message.error(res.data.msg || '修改失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            } else {
                // 添加模式
                this.$axios.post('/api/admin/song', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('添加成功');
                        this.songDialogVisible = false;
                        this.loadSongList();
                    } else {
                        this.$message.error(res.data.msg || '添加失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            }
        },
        deleteSong(row) {
            this.$axios.delete('/api/admin/song', {
                headers: { token: localStorage.getItem('token') },
                data: { song_id: row.song_id }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('删除成功');
                    this.loadSongList();
                }
            });
        },
        showAddConcertDialog() {
            this.isEditConcert = false;
            this.concertForm = {
                concert_id: null,
                concert_name: '',
                hold_date: '',
                location: '',
                band_id: null
            };
            this.concertDialogVisible = true;
        },
        editConcert(row) {
            this.isEditConcert = true;
            // 处理日期时间格式，转换为 Date 对象供日期时间选择器使用
            let holdDate = row.hold_date || '';
            if (holdDate && typeof holdDate === 'string') {
                // 将字符串格式的日期时间转换为 Date 对象
                holdDate = new Date(holdDate.replace(' ', 'T'));
            }
            this.concertForm = {
                concert_id: row.concert_id,
                concert_name: row.concert_name,
                hold_date: holdDate,
                location: row.location || '',
                band_id: row.band_id
            };
            this.concertDialogVisible = true;
        },
        saveConcert() {
            // 验证必填字段
            if (!this.concertForm.concert_name || !this.concertForm.concert_name.trim()) {
                this.$message.warning('请输入演唱会名称');
                return;
            }
            if (!this.concertForm.hold_date) {
                this.$message.warning('请选择举办时间');
                return;
            }
            if (!this.concertForm.band_id) {
                this.$message.warning('请输入乐队ID');
                return;
            }
            
            const formData = {
                concert_name: this.concertForm.concert_name.trim(),
                hold_date: this.formatDateTime(this.concertForm.hold_date),
                location: this.concertForm.location || '',
                band_id: parseInt(this.concertForm.band_id)
            };
            
            if (this.isEditConcert) {
                // 编辑模式
                formData.concert_id = this.concertForm.concert_id;
                this.$axios.put('/api/admin/concert', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('修改成功');
                        this.concertDialogVisible = false;
                        this.loadConcertList();
                    } else {
                        this.$message.error(res.data.msg || '修改失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            } else {
                // 添加模式
                this.$axios.post('/api/admin/concert', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('添加成功');
                        this.concertDialogVisible = false;
                        this.loadConcertList();
                    } else {
                        this.$message.error(res.data.msg || '添加失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            }
        },
        deleteConcert(row) {
            this.$axios.delete('/api/admin/concert', {
                headers: { token: localStorage.getItem('token') },
                data: { concert_id: row.concert_id }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('删除成功');
                    this.loadConcertList();
                }
            });
        },
        showAddFanDialog() {
            this.isEditFan = false;
            this.fanForm = {
                fan_id: null,
                fan_name: '',
                gender: '',
                age: null,
                occupation: '',
                education: ''
            };
            this.fanDialogVisible = true;
        },
        editFan(row) {
            this.isEditFan = true;
            this.fanForm = {
                fan_id: row.fan_id,
                fan_name: row.fan_name,
                gender: row.gender || '',
                age: row.age,
                occupation: row.occupation || '',
                education: row.education || ''
            };
            this.fanDialogVisible = true;
        },
        saveFan() {
            // 验证必填字段
            if (!this.fanForm.fan_name || !this.fanForm.fan_name.trim()) {
                this.$message.warning('请输入姓名');
                return;
            }
            
            const formData = {
                fan_name: this.fanForm.fan_name.trim(),
                gender: this.fanForm.gender || null,
                age: this.fanForm.age ? parseInt(this.fanForm.age) : null,
                occupation: this.fanForm.occupation || '',
                education: this.fanForm.education || ''
            };
            
            if (this.isEditFan) {
                // 编辑模式
                formData.fan_id = this.fanForm.fan_id;
                this.$axios.put('/api/admin/fan', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('修改成功');
                        this.fanDialogVisible = false;
                        this.loadFanList();
                    } else {
                        this.$message.error(res.data.msg || '修改失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            } else {
                // 添加模式
                this.$axios.post('/api/admin/fan', formData, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('添加成功');
                        this.fanDialogVisible = false;
                        this.loadFanList();
                    } else {
                        this.$message.error(res.data.msg || '添加失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            }
        },
        deleteFan(row) {
            this.$axios.delete('/api/admin/fan', {
                headers: { token: localStorage.getItem('token') },
                data: { fan_id: row.fan_id }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('删除成功');
                    this.loadFanList();
                }
            });
        },
        logout() {
            localStorage.clear();
            this.$router.push('/login');
        }
    }
}
</script>

<style scoped>
.header {
    height: 60px;
    line-height: 60px;
    background-color: #409EFF;
    color: white;
    font-size: 18px;
    padding-left: 20px;
}
.body {
    display: flex;
    height: calc(100vh - 60px);
}
.liner {
    width: 200px;
    background-color: #545c64;
}
.main {
    flex: 1;
    padding: 20px;
    overflow-y: auto;
}
</style>
