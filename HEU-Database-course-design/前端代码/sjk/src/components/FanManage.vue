<template>
    <div>
        <div class="header">
            <span>乐队数据库系统 - 歌迷用户界面</span>
            <el-button type="danger" size="small" style="float: right; margin-right: 20px;" @click="logout">退出登录</el-button>
        </div>
        <div class="body">
            <div class="liner">
                <el-menu default-active="1" class="el-menu-vertical-demo" background-color="#545c64" text-color="#fff"
                    active-text-color="#ffd04b" @select="handleselect">
                    <el-menu-item index="1">
                        <i class="el-icon-user"></i>
                        <span slot="title">个人信息</span>
                    </el-menu-item>
                    <el-menu-item index="2">
                        <i class="el-icon-star-on"></i>
                        <span slot="title">喜欢的乐队</span>
                    </el-menu-item>
                    <el-menu-item index="3">
                        <i class="el-icon-folder"></i>
                        <span slot="title">喜欢的专辑</span>
                    </el-menu-item>
                    <el-menu-item index="4">
                        <i class="el-icon-headset"></i>
                        <span slot="title">喜欢的歌曲</span>
                    </el-menu-item>
                    <el-menu-item index="5">
                        <i class="el-icon-microphone"></i>
                        <span slot="title">参加的演唱会</span>
                    </el-menu-item>
                    <el-menu-item index="6">
                        <i class="el-icon-view"></i>
                        <span slot="title">浏览专辑</span>
                    </el-menu-item>
                    <el-menu-item index="7">
                        <i class="el-icon-trophy"></i>
                        <span slot="title">专辑排名</span>
                    </el-menu-item>
                </el-menu>
            </div>
            <div class="main">
                <!-- 个人信息 -->
                <div v-show="active == 1">
                    <el-card>
                        <div slot="header">个人信息维护</div>
                        <el-form :model="fanInfo" label-width="120px">
                            <el-form-item label="姓名">
                                <el-input v-model="fanInfo.fan_name"></el-input>
                            </el-form-item>
                            <el-form-item label="性别">
                                <el-select v-model="fanInfo.gender">
                                    <el-option label="男" value="男"></el-option>
                                    <el-option label="女" value="女"></el-option>
                                </el-select>
                            </el-form-item>
                            <el-form-item label="年龄">
                                <el-input-number v-model="fanInfo.age" :min="1" :max="150"></el-input-number>
                            </el-form-item>
                            <el-form-item label="职业">
                                <el-input v-model="fanInfo.occupation"></el-input>
                            </el-form-item>
                            <el-form-item label="学历">
                                <el-input v-model="fanInfo.education"></el-input>
                            </el-form-item>
                            <el-form-item>
                                <el-button type="primary" @click="updateFanInfo">保存修改</el-button>
                            </el-form-item>
                        </el-form>
                    </el-card>
                </div>

                <!-- 喜欢的乐队 -->
                <div v-show="active == 2">
                    <el-button type="primary" @click="showAddBandDialog">添加喜欢的乐队</el-button>
                    <el-table :data="likeBandList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="band_name" label="乐队名称"></el-table-column>
                        <el-table-column prop="establish_data" label="成立时间" width="120"></el-table-column>
                        <el-table-column label="操作" width="150">
                            <template slot-scope="scope">
                                <el-button size="mini" type="danger" @click="deleteLikeBand(scope.row)">取消喜欢</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 添加喜欢的乐队对话框 -->
                <el-dialog title="添加喜欢的乐队" :visible.sync="bandDialogVisible" width="600px">
                    <el-input v-model="bandKeyword" placeholder="搜索乐队名称（按回车搜索）" style="width: 100%; margin-bottom: 20px;" @keyup.enter.native="loadBandListForSelection">
                        <el-button slot="append" icon="el-icon-search" @click="loadBandListForSelection"></el-button>
                    </el-input>
                    <el-table :data="bandListForSelection" style="width: 100%;" max-height="400">
                        <el-table-column prop="band_name" label="乐队名称"></el-table-column>
                        <el-table-column prop="establish_data" label="成立时间" width="120"></el-table-column>
                        <el-table-column label="操作" width="150">
                            <template slot-scope="scope">
                                <el-button size="mini" type="primary" @click="addLikeBand(scope.row)">添加</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                    <div slot="footer">
                        <el-button @click="bandDialogVisible = false">关闭</el-button>
                    </div>
                </el-dialog>

                <!-- 喜欢的专辑 -->
                <div v-show="active == 3">
                    <el-button type="primary" @click="showAddAlbumDialog">添加喜欢的专辑</el-button>
                    <el-table :data="likeAlbumList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="album_name" label="专辑名称"></el-table-column>
                        <el-table-column prop="publish_date" label="发布时间" width="120"></el-table-column>
                        <el-table-column prop="avg_score" label="平均分" width="100"></el-table-column>
                        <el-table-column label="操作" width="200">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="viewAlbumDetail(scope.row)">查看详情</el-button>
                                <el-button size="mini" type="danger" @click="deleteLikeAlbum(scope.row)">取消喜欢</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 添加喜欢的专辑对话框 -->
                <el-dialog title="添加喜欢的专辑" :visible.sync="albumDialogVisible" width="700px">
                    <el-input v-model="albumKeywordForDialog" placeholder="搜索专辑名称（按回车搜索）" style="width: 100%; margin-bottom: 20px;" @keyup.enter.native="loadAlbumListForSelection">
                        <el-button slot="append" icon="el-icon-search" @click="loadAlbumListForSelection"></el-button>
                    </el-input>
                    <el-table :data="albumListForSelection" style="width: 100%;" max-height="400">
                        <el-table-column prop="album_name" label="专辑名称"></el-table-column>
                        <el-table-column prop="publish_date" label="发布时间" width="120"></el-table-column>
                        <el-table-column prop="avg_score" label="平均分" width="100"></el-table-column>
                        <el-table-column label="操作" width="150">
                            <template slot-scope="scope">
                                <el-button size="mini" type="primary" @click="addLikeAlbumFromDialog(scope.row)">添加</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                    <div slot="footer">
                        <el-button @click="albumDialogVisible = false">关闭</el-button>
                    </div>
                </el-dialog>

                <!-- 喜欢的歌曲 -->
                <div v-show="active == 4">
                    <el-button type="primary" @click="showAddSongDialog">添加喜欢的歌曲</el-button>
                    <el-table :data="likeSongList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="song_name" label="歌曲名称"></el-table-column>
                        <el-table-column prop="song_writer" label="作词/作曲"></el-table-column>
                        <el-table-column label="操作" width="150">
                            <template slot-scope="scope">
                                <el-button size="mini" type="danger" @click="deleteLikeSong(scope.row)">取消喜欢</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 添加喜欢的歌曲对话框 -->
                <el-dialog title="添加喜欢的歌曲" :visible.sync="songDialogVisible" width="700px">
                    <el-input v-model="songKeywordForDialog" placeholder="搜索歌曲名称（按回车搜索）" style="width: 100%; margin-bottom: 20px;" @keyup.enter.native="loadSongListForSelection">
                        <el-button slot="append" icon="el-icon-search" @click="loadSongListForSelection"></el-button>
                    </el-input>
                    <el-table :data="songListForSelection" style="width: 100%;" max-height="400">
                        <el-table-column prop="song_name" label="歌曲名称"></el-table-column>
                        <el-table-column prop="song_writer" label="作词/作曲"></el-table-column>
                        <el-table-column label="操作" width="150">
                            <template slot-scope="scope">
                                <el-button size="mini" type="primary" @click="addLikeSongFromDialog(scope.row)">添加</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                    <div slot="footer">
                        <el-button @click="songDialogVisible = false">关闭</el-button>
                    </div>
                </el-dialog>

                <!-- 参加的演唱会 -->
                <div v-show="active == 5">
                    <el-button type="primary" @click="showAddConcertDialog">添加参加的演唱会</el-button>
                    <el-table :data="joinConcertList" style="width: 100%; margin-top: 20px;">
                        <el-table-column prop="concert_name" label="演唱会名称"></el-table-column>
                        <el-table-column prop="hold_date" label="举办时间" width="180"></el-table-column>
                        <el-table-column prop="location" label="地点"></el-table-column>
                        <el-table-column label="操作" width="150">
                            <template slot-scope="scope">
                                <el-button size="mini" type="danger" @click="deleteJoinConcert(scope.row)">取消参加</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 添加参加的演唱会对话框 -->
                <el-dialog title="添加参加的演唱会" :visible.sync="concertDialogVisible" width="700px">
                    <el-input v-model="concertKeywordForDialog" placeholder="搜索演唱会名称（按回车搜索）" style="width: 100%; margin-bottom: 20px;" @keyup.enter.native="loadConcertListForSelection">
                        <el-button slot="append" icon="el-icon-search" @click="loadConcertListForSelection"></el-button>
                    </el-input>
                    <el-table :data="concertListForSelection" style="width: 100%;" max-height="400">
                        <el-table-column prop="concert_name" label="演唱会名称"></el-table-column>
                        <el-table-column prop="hold_date" label="举办时间" width="180"></el-table-column>
                        <el-table-column prop="location" label="地点"></el-table-column>
                        <el-table-column label="操作" width="150">
                            <template slot-scope="scope">
                                <el-button size="mini" type="primary" @click="addJoinConcertFromDialog(scope.row)">添加</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                    <div slot="footer">
                        <el-button @click="concertDialogVisible = false">关闭</el-button>
                    </div>
                </el-dialog>

                <!-- 浏览专辑 -->
                <div v-show="active == 6">
                    <el-input v-model="albumKeyword" placeholder="搜索专辑" style="width: 300px; margin-bottom: 20px;" @keyup.enter.native="searchAlbums">
                        <el-button slot="append" icon="el-icon-search" @click="searchAlbums"></el-button>
                    </el-input>
                    <el-table :data="albumList" style="width: 100%;">
                        <el-table-column prop="album_name" label="专辑名称" width="200"></el-table-column>
                        <el-table-column prop="publish_date" label="发布时间" width="120"></el-table-column>
                        <el-table-column prop="avg_score" label="平均分" width="100"></el-table-column>
                        <el-table-column label="操作" width="200">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="viewAlbumDetail(scope.row)">查看详情</el-button>
                                <el-button size="mini" type="primary" @click="addLikeAlbum(scope.row)">喜欢</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>

                <!-- 专辑排名 -->
                <div v-show="active == 7">
                    <el-table :data="rankingList" style="width: 100%;">
                        <el-table-column prop="ranking" label="排名" width="80"></el-table-column>
                        <el-table-column prop="album_name" label="专辑名称"></el-table-column>
                        <el-table-column prop="avg_score" label="平均分" width="100"></el-table-column>
                        <el-table-column prop="review_count" label="评论数" width="100"></el-table-column>
                        <el-table-column label="操作" width="150">
                            <template slot-scope="scope">
                                <el-button size="mini" @click="viewAlbumDetail(scope.row)">查看详情</el-button>
                            </template>
                        </el-table-column>
                    </el-table>
                </div>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    name: 'FanManage',
    data() {
        return {
            active: '1',
            fanInfo: {},
            likeBandList: [],
            likeAlbumList: [],
            likeSongList: [],
            joinConcertList: [],
            albumList: [],
            rankingList: [],
            albumKeyword: '',
            // 添加喜欢的乐队对话框
            bandDialogVisible: false,
            bandListForSelection: [],
            bandKeyword: '',
            // 添加喜欢的专辑对话框
            albumDialogVisible: false,
            albumListForSelection: [],
            albumKeywordForDialog: '',
            // 添加喜欢的歌曲对话框
            songDialogVisible: false,
            songListForSelection: [],
            songKeywordForDialog: '',
            // 添加参加的演唱会对话框
            concertDialogVisible: false,
            concertListForSelection: [],
            concertKeywordForDialog: ''
        }
    },
    mounted() {
        this.loadFanInfo();
    },
    methods: {
        handleselect(key) {
            this.active = key;
            if (key == '1') this.loadFanInfo();
            else if (key == '2') this.loadLikeBandList();
            else if (key == '3') this.loadLikeAlbumList();
            else if (key == '4') this.loadLikeSongList();
            else if (key == '5') this.loadJoinConcertList();
            else if (key == '6') this.loadAlbumList();
            else if (key == '7') this.loadRankingList();
        },
        loadFanInfo() {
            this.$axios.get('/api/fan/info', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.fanInfo = res.data.data;
                }
            });
        },
        updateFanInfo() {
            this.$axios.put('/api/fan/info', this.fanInfo, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('修改成功');
                }
            });
        },
        loadLikeBandList() {
            return this.$axios.get('/api/fan/like/band', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.likeBandList = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
                return res;
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
                throw err;
            });
        },
        loadLikeAlbumList() {
            return this.$axios.get('/api/fan/like/album', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.likeAlbumList = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
                return res;
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
                throw err;
            });
        },
        loadLikeSongList() {
            return this.$axios.get('/api/fan/like/song', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.likeSongList = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
                return res;
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
                throw err;
            });
        },
        loadJoinConcertList() {
            return this.$axios.get('/api/fan/concert', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.joinConcertList = res.data.data;
                } else {
                    this.$message.error(res.data.msg || '加载失败');
                }
                return res;
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
                throw err;
            });
        },
        loadAlbumList() {
            const url = this.albumKeyword 
                ? `/api/fan/album/list?keyword=${this.albumKeyword}`
                : '/api/fan/album/list';
            this.$axios.get(url, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.albumList = res.data.data;
                }
            });
        },
        searchAlbums() {
            this.loadAlbumList();
        },
        loadRankingList() {
            this.$axios.get('/api/fan/album/ranking', {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.rankingList = res.data.data;
                }
            });
        },
        showAddBandDialog() {
            this.bandKeyword = '';
            this.bandDialogVisible = true;
            // 先加载已喜欢的乐队列表（如果还没加载），然后再加载所有乐队列表
            if (this.likeBandList.length === 0) {
                this.loadLikeBandList().then(() => {
                    this.loadBandListForSelection();
                });
            } else {
                this.loadBandListForSelection();
            }
        },
        loadBandListForSelection() {
            const url = this.bandKeyword 
                ? `/api/fan/band/list?keyword=${this.bandKeyword}`
                : '/api/fan/band/list';
            this.$axios.get(url, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    // 过滤掉已经喜欢的乐队
                    const likedBandIds = this.likeBandList.map(band => band.band_id);
                    this.bandListForSelection = res.data.data.filter(band => !likedBandIds.includes(band.band_id));
                    
                    if (this.bandListForSelection.length === 0 && this.bandKeyword) {
                        this.$message.info('未找到匹配的乐队或所有乐队已添加');
                    }
                } else {
                    this.bandListForSelection = [];
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.bandListForSelection = [];
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        addLikeBand(row) {
            this.$axios.post('/api/fan/like/band', {
                band_id: row.band_id
            }, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('添加成功');
                    // 从选择列表中移除已添加的乐队
                    this.bandListForSelection = this.bandListForSelection.filter(band => band.band_id !== row.band_id);
                    // 刷新喜欢的乐队列表
                    this.loadLikeBandList();
                } else {
                    this.$message.error(res.data.msg || '添加失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        deleteLikeBand(row) {
            this.$confirm('确定取消喜欢该乐队吗？', '提示', {
                type: 'warning'
            }).then(() => {
                this.$axios.delete('/api/fan/like/band', {
                    headers: { token: localStorage.getItem('token') },
                    data: { band_id: row.band_id }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('取消喜欢成功');
                        this.loadLikeBandList();
                    } else {
                        this.$message.error(res.data.msg || '操作失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            }).catch(() => {});
        },
        showAddAlbumDialog() {
            this.albumKeywordForDialog = '';
            this.albumDialogVisible = true;
            // 先加载已喜欢的专辑列表（如果还没加载），然后再加载所有专辑列表
            if (this.likeAlbumList.length === 0) {
                this.loadLikeAlbumList().then(() => {
                    this.loadAlbumListForSelection();
                });
            } else {
                this.loadAlbumListForSelection();
            }
        },
        loadAlbumListForSelection() {
            const url = this.albumKeywordForDialog 
                ? `/api/fan/album/list?keyword=${this.albumKeywordForDialog}`
                : '/api/fan/album/list';
            this.$axios.get(url, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    // 过滤掉已经喜欢的专辑
                    const likedAlbumIds = this.likeAlbumList.map(album => album.album_id);
                    this.albumListForSelection = res.data.data.filter(album => !likedAlbumIds.includes(album.album_id));
                    
                    if (this.albumListForSelection.length === 0 && this.albumKeywordForDialog) {
                        this.$message.info('未找到匹配的专辑或所有专辑已添加');
                    }
                } else {
                    this.albumListForSelection = [];
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.albumListForSelection = [];
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        addLikeAlbumFromDialog(row) {
            this.$axios.post('/api/fan/like/album', {
                album_id: row.album_id
            }, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('添加成功');
                    // 从选择列表中移除已添加的专辑
                    this.albumListForSelection = this.albumListForSelection.filter(album => album.album_id !== row.album_id);
                    // 刷新喜欢的专辑列表
                    this.loadLikeAlbumList();
                } else {
                    this.$message.error(res.data.msg || '添加失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        deleteLikeAlbum(row) {
            this.$confirm('确定取消喜欢该专辑吗？', '提示', {
                type: 'warning'
            }).then(() => {
                this.$axios.delete('/api/fan/like/album', {
                    headers: { token: localStorage.getItem('token') },
                    data: { album_id: row.album_id }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('取消喜欢成功');
                        this.loadLikeAlbumList();
                    } else {
                        this.$message.error(res.data.msg || '操作失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            }).catch(() => {});
        },
        addLikeAlbum(row) {
            // 这个函数用于在浏览专辑页面中直接添加
            this.$axios.post('/api/fan/like/album', {
                album_id: row.album_id
            }, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('添加成功');
                    // 如果当前在喜欢的专辑页面，刷新列表
                    if (this.active == '3') {
                        this.loadLikeAlbumList();
                    }
                } else {
                    this.$message.error(res.data.msg || '添加失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        showAddSongDialog() {
            this.songKeywordForDialog = '';
            this.songDialogVisible = true;
            // 先加载已喜欢的歌曲列表（如果还没加载），然后再加载所有歌曲列表
            if (this.likeSongList.length === 0) {
                this.loadLikeSongList().then(() => {
                    this.loadSongListForSelection();
                });
            } else {
                this.loadSongListForSelection();
            }
        },
        loadSongListForSelection() {
            const url = this.songKeywordForDialog 
                ? `/api/fan/song/list?keyword=${this.songKeywordForDialog}`
                : '/api/fan/song/list';
            this.$axios.get(url, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    // 过滤掉已经喜欢的歌曲
                    const likedSongIds = this.likeSongList.map(song => song.song_id);
                    this.songListForSelection = res.data.data.filter(song => !likedSongIds.includes(song.song_id));
                    
                    if (this.songListForSelection.length === 0 && this.songKeywordForDialog) {
                        this.$message.info('未找到匹配的歌曲或所有歌曲已添加');
                    }
                } else {
                    this.songListForSelection = [];
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.songListForSelection = [];
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        addLikeSongFromDialog(row) {
            this.$axios.post('/api/fan/like/song', {
                song_id: row.song_id
            }, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('添加成功');
                    // 从选择列表中移除已添加的歌曲
                    this.songListForSelection = this.songListForSelection.filter(song => song.song_id !== row.song_id);
                    // 刷新喜欢的歌曲列表
                    this.loadLikeSongList();
                } else {
                    this.$message.error(res.data.msg || '添加失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        deleteLikeSong(row) {
            this.$confirm('确定取消喜欢该歌曲吗？', '提示', {
                type: 'warning'
            }).then(() => {
                this.$axios.delete('/api/fan/like/song', {
                    headers: { token: localStorage.getItem('token') },
                    data: { song_id: row.song_id }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('取消喜欢成功');
                        this.loadLikeSongList();
                    } else {
                        this.$message.error(res.data.msg || '操作失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            }).catch(() => {});
        },
        showAddConcertDialog() {
            this.concertKeywordForDialog = '';
            this.concertDialogVisible = true;
            // 先加载已参加的演唱会列表（如果还没加载），然后再加载所有演唱会列表
            if (this.joinConcertList.length === 0) {
                this.loadJoinConcertList().then(() => {
                    this.loadConcertListForSelection();
                });
            } else {
                this.loadConcertListForSelection();
            }
        },
        loadConcertListForSelection() {
            const url = this.concertKeywordForDialog 
                ? `/api/fan/concert/list?keyword=${this.concertKeywordForDialog}`
                : '/api/fan/concert/list';
            this.$axios.get(url, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    // 过滤掉已经参加的演唱会
                    const joinedConcertIds = this.joinConcertList.map(concert => concert.concert_id);
                    this.concertListForSelection = res.data.data.filter(concert => !joinedConcertIds.includes(concert.concert_id));
                    
                    if (this.concertListForSelection.length === 0 && this.concertKeywordForDialog) {
                        this.$message.info('未找到匹配的演唱会或所有演唱会已添加');
                    }
                } else {
                    this.concertListForSelection = [];
                    this.$message.error(res.data.msg || '加载失败');
                }
            }).catch(err => {
                this.concertListForSelection = [];
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        addJoinConcertFromDialog(row) {
            this.$axios.post('/api/fan/concert', {
                concert_id: row.concert_id
            }, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    this.$message.success('添加成功');
                    // 从选择列表中移除已添加的演唱会
                    this.concertListForSelection = this.concertListForSelection.filter(concert => concert.concert_id !== row.concert_id);
                    // 刷新参加的演唱会列表
                    this.loadJoinConcertList();
                } else {
                    this.$message.error(res.data.msg || '添加失败');
                }
            }).catch(err => {
                this.$message.error('网络请求失败');
                console.error(err);
            });
        },
        deleteJoinConcert(row) {
            this.$confirm('确定取消参加该演唱会吗？', '提示', {
                type: 'warning'
            }).then(() => {
                this.$axios.delete('/api/fan/concert', {
                    headers: { token: localStorage.getItem('token') },
                    data: { concert_id: row.concert_id }
                }).then(res => {
                    if (res.data.code == 200) {
                        this.$message.success('取消参加成功');
                        this.loadJoinConcertList();
                    } else {
                        this.$message.error(res.data.msg || '操作失败');
                    }
                }).catch(err => {
                    this.$message.error('网络请求失败');
                    console.error(err);
                });
            }).catch(() => {});
        },
        viewAlbumDetail(row) {
            // 查看专辑详情和评论
            this.$axios.get(`/api/fan/album/detail?album_id=${row.album_id}`, {
                headers: { token: localStorage.getItem('token') }
            }).then(res => {
                if (res.data.code == 200) {
                    // 显示详情对话框
                    this.$alert(`专辑：${res.data.data.album.album_name}<br/>平均分：${res.data.data.album.avg_score}<br/>评论数：${res.data.data.reviews.length}`, '专辑详情', {
                        dangerouslyUseHTMLString: true
                    });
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
