<template>
    <div>
        <div class="header">
            <span>乐队数据库系统 - 乐队用户界面</span>
            <el-button type="danger" size="small" style="float: right; margin-right: 20px;" @click="logout">退出登录</el-button>
        </div>
        <div class="body">
            <div class="liner">
                <el-menu default-active="1" class="el-menu-vertical-demo" background-color="#545c64" text-color="#fff"
                    active-text-color="#ffd04b" @select="handleselect">
                    <el-menu-item index="1">
                        <i class="el-icon-info"></i>
                        <span slot="title">乐队信息</span>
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
                        <span slot="title">我的歌迷</span>
                    </el-menu-item>
                    <el-menu-item index="7">
                        <i class="el-icon-chat-line-round"></i>
                        <span slot="title">专辑乐评</span>
                    </el-menu-item>
                </el-menu>
            </div>
            <div class="main">
                <!-- 乐队信息 -->
                <div v-show="active == 1">
                    <el-card>
                        <div slot="header">乐队信息</div>
                        <el-form :model="bandInfo" label-width="120px">
                            <el-form-item label="乐队名称">
                                <el-input v-model="bandInfo.band_name"></el-input>
                            </el-form-item>
                            <el-form-item label="成立时间">
                                <el-date-picker v-model="bandInfo.establish_data" type="date"></el-date-picker>
                            </el-form-item>
                            <el-form-item label="乐队介绍">
                                <el-input type="textarea" v-model="bandInfo.band_intro" :rows="5"></el-input>
                            </el-form-item>
                            <el-form-item>
                                <el-button type="primary" @click="updateBandInfo">保存修改</el-button>
                            </el-form-item>
                        </el-form>
                    </el-card>
                </div>

                <!-- 成员管理 -->
                <div v-show="active == 2">
                    <el-button type="primary" @click="showAddMemberDialog">添加成员</el-button>
                    <el-table :data="memberList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="member_name" label="姓名"></el-table-column>
                        <el-table-column prop="gender" label="性别" width="80"></el-table-column>
                        <el-table-column prop="age" label="年龄" width="80"></el-table-column>
                        <el-table-column prop="role" label="角色"></el-table-column>
                        <el-table-column prop="join_date" label="加入时间" width="180"></el-table-column>
                        <el-table-column label="操作" width="200">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="editMember(scope.row)">编辑</el-button>
                                <el-button size="mini" type="danger" @click="deleteMember(scope.row)">删除</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 添加/编辑成员对话框 -->
                <el-dialog :title="isEditMember ? '编辑成员' : '添加成员'" :visible.sync="memberDialogVisible" width="500px">
                    <el-form :model="memberForm" label-width="100px">
                        <el-form-item label="姓名">
                            <el-input v-model="memberForm.member_name"></el-input>
                        </el-form-item>
                        <el-form-item label="性别">
                            <el-select v-model="memberForm.gender" placeholder="请选择性别">
                                <el-option label="男" value="男"></el-option>
                                <el-option label="女" value="女"></el-option>
                            </el-select>
                        </el-form-item>
                        <el-form-item label="年龄">
                            <el-input-number v-model="memberForm.age" :min="1" :max="100"></el-input-number>
                        </el-form-item>
                        <el-form-item label="角色">
                            <el-input v-model="memberForm.role" placeholder="如：主唱、吉他手等"></el-input>
                        </el-form-item>
                        <el-form-item label="加入时间">
                            <el-date-picker v-model="memberForm.join_date" type="datetime" placeholder="选择日期时间"></el-date-picker>
                        </el-form-item>
                        <el-form-item label="离开时间">
                            <el-date-picker v-model="memberForm.leave_date" type="datetime" placeholder="选择日期时间（可选）"></el-date-picker>
                        </el-form-item>
                    </el-form>
                    <div slot="footer">
                        <el-button @click="memberDialogVisible = false">取消</el-button>
                        <el-button type="primary" @click="saveMember">确定</el-button>
                    </div>
                </el-dialog>

                <!-- 专辑管理 -->
                <div v-show="active == 3">
                    <el-button type="primary" @click="showAddAlbumDialog">添加专辑</el-button>
                    <el-table :data="albumList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="album_name" label="专辑名称"></el-table-column>
                        <el-table-column prop="publish_date" label="发布时间" width="120"></el-table-column>
                        <el-table-column prop="avg_score" label="平均分" width="100"></el-table-column>
                        <el-table-column label="操作" width="200">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="editAlbum(scope.row)">编辑</el-button>
                                <el-button size="mini" type="danger" @click="deleteAlbum(scope.row)">删除</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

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
                        <!-- 编辑模式下显示歌曲列表 -->
                        <el-form-item label="专辑歌曲" v-if="isEditAlbum">
                            <el-table :data="albumSongList" style="width: 100%;" max-height="200" v-if="albumSongList.length > 0">
                                <el-table-column prop="song_name" label="歌曲名称" width="180"></el-table-column>
                                <el-table-column prop="song_writer" label="作词/作曲"></el-table-column>
                            </el-table>
                            <div v-else style="text-align: center; padding: 20px; color: #999; border: 1px solid #e4e7ed; border-radius: 4px;">
                                该专辑暂无歌曲
                            </div>
                        </el-form-item>
                    </el-form>
                    <div slot="footer">
                        <el-button @click="albumDialogVisible = false">取消</el-button>
                        <el-button type="primary" @click="saveAlbum">确定</el-button>
                    </div>
                </el-dialog>

                <!-- 歌曲管理 -->
                <div v-show="active == 4">
                    <el-button type="primary" @click="showAddSongDialog">添加歌曲</el-button>
                    <el-table :data="songList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="song_name" label="歌曲名称"></el-table-column>
                        <el-table-column prop="song_writer" label="作词/作曲"></el-table-column>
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
                        <el-table-column prop="concert_name" label="演唱会名称"></el-table-column>
                        <el-table-column prop="hold_date" label="举办时间" width="180"></el-table-column>
                        <el-table-column prop="location" label="地点"></el-table-column>
                        <el-table-column label="操作" width="200">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="editConcert(scope.row)">编辑</el-button>
                                <el-button size="mini" type="danger" @click="deleteConcert(scope.row)">删除</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 添加/编辑歌曲对话框 -->
                <el-dialog :title="isEditSong ? '编辑歌曲' : '添加歌曲'" :visible.sync="songDialogVisible" width="500px">
                    <el-form :model="songForm" label-width="100px">
                        <el-form-item label="歌曲名称">
                            <el-input v-model="songForm.song_name" placeholder="请输入歌曲名称"></el-input>
                        </el-form-item>
                        <el-form-item label="作词/作曲">
                            <el-input v-model="songForm.song_writer" placeholder="请输入作词/作曲"></el-input>
                        </el-form-item>
                        <el-form-item label="所属专辑">
                            <el-select v-model="songForm.album_id" placeholder="请选择所属专辑" style="width: 100%;">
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

                <!-- 添加演唱会对话框 -->
                <el-dialog title="添加演唱会" :visible.sync="concertDialogVisible" width="500px">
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
                    </el-form>
                    <div slot="footer">
                        <el-button @click="concertDialogVisible = false">取消</el-button>
                        <el-button type="primary" @click="saveConcert">确定</el-button>
                    </div>
                </el-dialog>

                <!-- 我的歌迷 -->
                <div v-show="active == 6">
                    <el-table :data="fanList" style="width: 100%;">
                        <el-table-column prop="fan_name" label="姓名"></el-table-column>
                        <el-table-column prop="gender" label="性别" width="80"></el-table-column>
                        <el-table-column prop="age" label="年龄" width="80"></el-table-column>
                        <el-table-column prop="occupation" label="职业"></el-table-column>
                        <el-table-column prop="education" label="学历"></el-table-column>
                    </el-table>
                </div>

                <!-- 专辑乐评 -->
                <div v-show="active == 7">
                    <el-table :data="reviewList" style="width: 100%;">
                        <el-table-column prop="album_name" label="专辑名称"></el-table-column>
                        <el-table-column prop="fan_name" label="歌迷"></el-table-column>
                        <el-table-column prop="score" label="评分" width="80"></el-table-column>
                        <el-table-column prop="review_content" label="评论内容"></el-table-column>
                        <el-table-column prop="review_time" label="评论时间" width="180"></el-table-column>
                    </el-table>
                </div>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    name: 'BandManage',
    data() {
        return {
            active: '1',
            bandInfo: {},
            memberList: [],
            albumList: [],
            songList: [],
            concertList: [],
            fanList: [],
            reviewList: [],
            // 添加/编辑成员对话框
            memberDialogVisible: false,
            memberForm: {
                member_id: null,
                member_name: '',
                gender: '',
                age: null,
                role: '',
                join_date: '',
                leave_date: null
            },
            isEditMember: false, // 标识是编辑还是添加
            // 添加/编辑专辑对话框
            albumDialogVisible: false,
            albumForm: {
                album_id: null,
                album_name: '',
                publish_date: '',
                album_intro: ''
            },
            isEditAlbum: false, // 标识是编辑还是添加
            albumSongList: [], // 专辑下的歌曲列表
            // 添加演唱会对话框
            concertDialogVisible: false,
            concertForm: {
                concert_name: '',
                hold_date: '',
                location: ''
            },
            // 添加/编辑歌曲对话框
            songDialogVisible: false,
            songForm: {
                song_id: null,
                song_name: '',
                song_writer: '',
                album_id: null
            },
            isEditSong: false, // 标识是编辑还是添加
            // 用于歌曲对话框的专辑列表（仅该乐队的专辑）
            albumListForSong: []
        }
    },
    mounted() {
        this.loadBandInfo();
    },
    methods: {
        handleselect(key) {
            this.active = key;
            if (key == '1') this.loadBandInfo();
            else if (key == '2') this.loadMemberList();
            else if (key == '3') this.loadAlbumList();
            else if (key == '4') this.loadSongList();
            else if (key == '5') this.loadConcertList();
            else if (key == '6') this.loadFanList();
            else if (key == '7') this.loadReviewList();
        },
        loadBandInfo() {
            this.$axios.get('/api/band/info', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.bandInfo = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        updateBandInfo() {
            this.$axios.put('/api/band/info', this.bandInfo, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('修改成功');
                }
            });
        },
        loadMemberList() {
            this.$axios.get('/api/band/member', {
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
            this.$axios.get('/api/band/album', {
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
            this.$axios.get('/api/band/song', {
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
            this.$axios.get('/api/band/concert', {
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
            this.$axios.get('/api/band/fans', {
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
        loadReviewList() {
            this.$axios.get('/api/band/reviews', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.reviewList = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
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
                leave_date: null
            };
            this.memberDialogVisible = true;
        },
        // eslint-disable-next-line no-unused-vars
        editMember(row) {
            this.isEditMember = true;
            this.memberForm = {
                member_id: row.member_id,
                member_name: row.member_name,
                gender: row.gender,
                age: row.age,
                role: row.role,
                join_date: row.join_date || '',
                leave_date: row.leave_date || null
            };
            this.memberDialogVisible = true;
        },
        formatDateTime(date) {
            if (!date) return null;
            if (typeof date === 'string') return date;
            const d = new Date(date);
            const year = d.getFullYear();
            const month = String(d.getMonth() + 1).padStart(2, '0');
            const day = String(d.getDate()).padStart(2, '0');
            const hours = String(d.getHours()).padStart(2, '0');
            const minutes = String(d.getMinutes()).padStart(2, '0');
            const seconds = String(d.getSeconds()).padStart(2, '0');
            return `${year}-${month}-${day} ${hours}:${minutes}:${seconds}`;
        },
        saveMember() {
            const formData = {
                ...this.memberForm,
                join_date: this.formatDateTime(this.memberForm.join_date),
                leave_date: this.formatDateTime(this.memberForm.leave_date)
            };
            
            if (this.isEditMember) {
                // 编辑模式：使用 PUT 请求
                this.$axios.put('/api/band/member', formData, {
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
                // 添加模式：使用 POST 请求
                this.$axios.post('/api/band/member', formData, {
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
        deleteMember(row) {
            this.$axios.delete('/api/band/member', {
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
                album_intro: ''
            };
            this.albumSongList = []; // 添加模式下清空歌曲列表
            this.albumDialogVisible = true;
        },
        // eslint-disable-next-line no-unused-vars
        editAlbum(row) {
            this.isEditAlbum = true;
            // 处理日期格式，确保能正确显示在日期选择器中
            let publishDate = row.publish_date || '';
            if (publishDate && typeof publishDate === 'string') {
                // 如果是字符串格式的日期，转换为 Date 对象
                publishDate = publishDate.includes(' ') ? publishDate.split(' ')[0] : publishDate;
            }
            this.albumForm = {
                album_id: row.album_id,
                album_name: row.album_name,
                publish_date: publishDate,
                album_intro: row.album_intro || ''
            };
            // 先打开对话框，然后加载该专辑的歌曲列表
            this.albumDialogVisible = true;
            this.loadAlbumSongs(row.album_id);
        },
        loadAlbumSongs(album_id) {
            if (!album_id) {
                this.albumSongList = [];
                return;
            }
            // 使用专门的API获取该专辑下的所有歌曲
            this.$axios.get(`/api/band/album/songs?album_id=${album_id}`, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200 && res.data.data) {
                    this.albumSongList = res.data.data;
                } else {
                    this.albumSongList = [];
                    console.error('加载失败:', res.data.msg);
                }
            }).catch(err => {
                this.albumSongList = [];
                console.error('加载专辑歌曲失败:', err);
            });
        },
        formatDate(date) {
            if (!date) return null;
            if (typeof date === 'string') {
                // 如果是字符串，提取日期部分
                return date.includes(' ') ? date.split(' ')[0] : date;
            }
            // 如果是 Date 对象，格式化为 YYYY-MM-DD
            const d = new Date(date);
            const year = d.getFullYear();
            const month = String(d.getMonth() + 1).padStart(2, '0');
            const day = String(d.getDate()).padStart(2, '0');
            return `${year}-${month}-${day}`;
        },
        saveAlbum() {
            const formData = {
                ...this.albumForm,
                publish_date: this.formatDate(this.albumForm.publish_date)
            };
            
            if (this.isEditAlbum) {
                // 编辑模式：使用 PUT 请求
                this.$axios.put('/api/band/album', formData, {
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
                // 添加模式：使用 POST 请求
                this.$axios.post('/api/band/album', formData, {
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
            this.$axios.delete('/api/band/album', {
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
            // 先加载该乐队的专辑列表，加载完成后再打开对话框
            this.$axios.get('/api/band/album', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.albumListForSong = res.data.data;
                    this.songDialogVisible = true;
                    if (res.data.data.length === 0) {
                        this.$message.warning('请先创建专辑，再添加歌曲');
                    }
                } else {
                    this.$message.error(res.data.msg || '加载专辑列表失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        editSong(row) {
            this.isEditSong = true;
            this.songForm = {
                song_id: row.song_id,
                song_name: row.song_name,
                song_writer: row.song_writer,
                album_id: row.album_id
            };
            // 加载专辑列表
            this.$axios.get('/api/band/album', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.albumListForSong = res.data.data;
                    this.songDialogVisible = true;
                } else {
                    this.$message.error(res.data.msg || '加载专辑列表失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        saveSong() {
            if (!this.songForm.album_id) {
                this.$message.warning('请选择所属专辑');
                return;
            }
            
            if (this.isEditSong) {
                // 编辑模式：使用管理员API的PUT方法
                this.$axios.put('/api/admin/song', {
                    song_id: this.songForm.song_id,
                    song_name: this.songForm.song_name,
                    song_writer: this.songForm.song_writer,
                    album_id: this.songForm.album_id
                }, {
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
                // 添加模式：先创建歌曲，再关联到乐队
                this.$axios.post('/api/admin/song', {
                    song_name: this.songForm.song_name,
                    song_writer: this.songForm.song_writer,
                    album_id: this.songForm.album_id
                }, {
                    headers: { token: localStorage.getItem('token') }
                }).then(res => {
                    if (res.data.code == 200) {
                        // 创建成功后，需要获取song_id并关联到乐队
                        this.associateSongToBand(this.songForm.song_name, this.songForm.album_id);
                    } else {
                        this.$message.error(res.data.msg || '创建歌曲失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            }
        },
        associateSongToBand(song_name, album_id) {
            // 查询刚创建的歌曲ID
            this.$axios.get('/api/admin/song', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    // 找到刚创建的歌曲（根据名称和专辑ID）
                    const song = res.data.data.find(s => 
                        s.song_name === song_name && s.album_id === album_id
                    );
                    if (song && song.song_id) {
                        // 关联歌曲到乐队
                        this.$axios.post('/api/band/song', {
                            song_id: song.song_id
                        }, {
                            headers: { token: localStorage.getItem('token') }
                        }).then(res2 => {
                            if (res2.data.code == 200) {
                                this.$message.success('添加成功');
                                this.songDialogVisible = false;
                                this.loadSongList();
                            } else {
                                this.$message.error(res2.data.msg || '关联失败');
                            }
                        });
                    } else {
                        this.$message.error('未找到创建的歌曲');
                    }
                }
            });
        },
        deleteSong(row) {
            this.$axios.delete('/api/band/song', {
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
            this.concertForm = {
                concert_name: '',
                hold_date: '',
                location: ''
            };
            this.concertDialogVisible = true;
        },
        saveConcert() {
            this.$axios.post('/api/band/concert', this.concertForm, {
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
        },
        // eslint-disable-next-line no-unused-vars
        editConcert(row) {},
        deleteConcert(row) {
            this.$axios.delete('/api/band/concert', {
                headers: { token: localStorage.getItem('token') },
                data: { concert_id: row.concert_id }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('删除成功');
                    this.loadConcertList();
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
