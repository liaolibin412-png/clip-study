# 案例总表

> 所有指标来自各 `cases/<id>/facts.json`（由 `tools/archive_case.py` 从 `breakdown.json` 提取）。
> 人工看图结论单独标注，不混入工具实测列。生成日期：2026-12-24。

## 已归档案例

| 案例 | 时长 / 画幅 | 镜数 | 均镜长 | 字幕 | 工具估 BPM | `beat_synced_edit` | 人工复核状态 |
|---|---|---:|---:|---:|---:|---|---|
| [`2026-12-24_shanxi-arch`](cases/2026-12-24_shanxi-arch/notes.md) · @长安范儿 山西古建文旅 | 284.6s · 1280×720 | 178 | 1.599s | 134 句，均 7.4 字 | 156.6 | False | 抽样 7 镜看图（未全量并入） |
| [`2026-12-24_xinjiang-86cuts`](cases/2026-12-24_xinjiang-86cuts/notes.md) · @王松傲寒 86 段新疆卡点 | 26.5s · 900×720 | 70（独立帧差 85） | 0.379s | 0 | 145.6（网格拟合 150.0） | False（工具误判，实为真卡点） | storyboard 看图确认实拍 |
| [`2026-12-24_autoclip-baseline`](cases/2026-12-24_autoclip-baseline/notes.md) · autoclip 自产基线 | 23.9s · 1080×1920 | 6 | 3.989s | 6 句，均 8.8 字 | 129.2 | False | 全量 6 镜看图复核 + `apply-review` |
| [`2026-12-25_yichun-ganpai`](cases/2026-12-25_yichun-ganpai/notes.md) · @林千予 宜春赣派建筑文旅片 | 73.883s · 1280×720 | 61 | 1.211s | 23 句，均 6.0 字 | 141.6 | False | QwenWork抽样看图(原尺寸帧+storyboard) |
| [`2026-12-25_wanzhou-fish`](cases/2026-12-25_wanzhou-fish/notes.md) · @长安范儿 峡江之畔，有鱼相伴！万州烤鱼非遗片 | 163.797s · 1280×720 | 137 | 1.196s | 47 句，均 7.9 字 | 156.6 | False | 研数(抽样看图10/137：storyboard+原尺寸帧；未全量并入) |
| [`2026-12-25_universal-opening`](cases/2026-12-25_universal-opening/notes.md) · @泪白学剪辑 万能开场来啦（剪映9种开场教程） | 17.8s · 1280×720 | 7 | 2.543s | 0 | 129.2 | False | 研数(全量看图7/7：storyboard+原尺寸帧) |
| [`2026-12-25_2026-memory-tutorial`](cases/2026-12-25_2026-memory-tutorial/notes.md) · @橙子学剪辑 2026年度回忆碎片教程 | 106.033s · 720×1556 | 51 | 2.079s | 73 句，均 6.4 字 | 129.2 | False | QwenWork抽样看图(原尺寸帧确认屏幕录制) |
| [`2026-12-25_vlog-beat-tutorial`](cases/2026-12-25_vlog-beat-tutorial/notes.md) · @帧帧爱剪辑 今天学习vlog卡点效果（剪映实操教程） | 278.667s · 1280×720 | 58 | 4.805s | 79 句，均 9.0 字 | 120.2 | False | 研数(抽样看图8/58：storyboard+原尺寸帧；未全量并入) |
| [`2026-12-25_hulunbuir-leba`](cases/2026-12-25_hulunbuir-leba/notes.md) · @长安范儿 呼伦贝尔列巴飘香 | 191.391s · 1280×720 | 116 | 1.65s | 49 句，均 11.3 字 | 101.3 | False | QwenWork抽样看图(原尺寸帧全实拍确认) |
| [`2026-12-25_2026-grand-exit`](cases/2026-12-25_2026-grand-exit/notes.md) · @Paulowade.晓书 四面八方皆是前方，我的2026即将迎来盛大退场（旅拍器材快剪） | 37.12s · 1280×720 | 38 | 0.977s | 33 句，均 9.9 字 | 132.5 | False | 研数(抽样看图13/38：storyboard+原尺寸多帧拼图；未全量并入) |
| [`2026-12-25_ai-edit-fata`](cases/2026-12-25_ai-edit-fata/notes.md) · @Vikki的无限进化 AI剪辑大法合集 | 97.7s · 1280×720 | 47 | 2.079s | 78 句，均 10.1 字 | 127.6 | False | QwenWork抽样看图(真人出镜+界面演示确认) |
| [`2026-12-25_bj-autumn-cinematic`](cases/2026-12-25_bj-autumn-cinematic/notes.md) · @西江月 电影感北京秋色 | 51.267s · 1280×720 | 23 | 2.229s | 10 句，均 6.4 字 | 110.0 | False | QwenWork抽样看图(原尺寸帧确认letterbox+实拍) |
| [`2026-12-25_fastcut-logic`](cases/2026-12-25_fastcut-logic/notes.md) · @自由摄影 超实用【快剪】技巧，一学就会 | 255.76s · 1280×720 | 132 | 1.938s | 20 句，均 5.2 字 | None | False | 研数(抽样看图12/132：storyboard+原尺寸多帧拼图；未全量并入) |
| [`2026-12-25_breakout-3d`](cases/2026-12-25_breakout-3d/notes.md) · @琉年教剪辑 人物如何冲出画面（裸眼3D教程） | 46.9s · 720×1280 | 10 | 4.69s | 25 句，均 12.7 字 | None | False | 研数(全量看图10/10：storyboard+原尺寸多帧拼图；apply-review已并入) |
| [`2026-12-25_vlog-kadian-tutorial`](cases/2026-12-25_vlog-kadian-tutorial/notes.md) · @帧帧爱剪辑 剪映vlog卡点教程 | 278.667s · 1280×720 | 58 | 4.805s | 79 句，均 9.0 字 | 120.2 | False | QwenWork抽样看图(屏幕录制UI确认) |
| [`2026-12-25_music-ending`](cases/2026-12-25_music-ending/notes.md) · @北京映美剪辑实战学院 万能音乐收尾技巧（四个声音设计方法） | 289.8s · 1280×720 | 30 | 9.66s | 66 句，均 10.9 字 | 139.7 | False | 研数(抽样看图11/30：storyboard+原尺寸多帧拼图；未全量并入) |
| [`2026-12-25_simple-edit-tutorial`](cases/2026-12-25_simple-edit-tutorial/notes.md) · @木木大XX 剪辑不用太复杂教程 | 308.008s · 960×720 | 79 | 3.899s | 191 句，均 9.9 字 | None | False | QwenWork抽样看图(口播+风景+电影片段确认) |
| [`2026-12-25_breathing-room`](cases/2026-12-25_breathing-room/notes.md) · @小柒教剪辑 什么是剪辑中的呼吸感？ | 35.133s · 1280×720 | 25 | 1.405s | 14 句，均 8.7 字 | 97.5 | False | 研数(全量看图25/25：storyboard+原尺寸多帧拼图；apply-review已并入但改判0个) |
| [`2026-12-25_wiper-mask`](cases/2026-12-25_wiper-mask/notes.md) · @叶子剪辑 超火的！蒙版雨刷转场 教程来啦 | 269.0s · 1280×720 | 94 | 2.862s | 50 句，均 5.6 字 | None | False | 研数(抽样看图13/94：storyboard+原尺寸多帧拼图；未全量并入) |
| [`2026-12-25_quadscreen-intro`](cases/2026-12-25_quadscreen-intro/notes.md) · @剪辑师晓 四分屏vlog开场教程 | 256.133s · 1280×720 | 49 | 5.227s | 0 | 184.6 | False | QwenWork抽样看图(四分屏成片+界面确认) |
| [`2026-12-25_occlusion-cut-tutorial`](cases/2026-12-25_occlusion-cut-tutorial/notes.md) · @想拍电影的跑车 万能旅拍快切转场教程 | 100.901s · 1280×720 | 53 | 1.904s | 0 | 117.5 | False | QwenWork抽样看图(成片演示+界面确认) |
| [`2026-12-25_xiaolin-ai-edit-system`](cases/2026-12-25_xiaolin-ai-edit-system/notes.md) · @FredTalk 小Lin说风格AI全自动剪辑 | 152.1s · 1280×720 | 28 | 5.432s | 0 | 103.4 | False | QwenWork抽样看图(设计规范面板确认) |
| [`2026-12-25_mask-reverse-intro`](cases/2026-12-25_mask-reverse-intro/notes.md) · @阿松剪辑 蒙版倒放做Vlog片头教程 | 274.0s · 1280×720 | 70 | 3.914s | 0 | 107.7 | False | QwenWork抽样看图(屏幕录制界面确认) |
| [`2026-12-25_go4x4-slow-pace-analysis`](cases/2026-12-25_go4x4-slow-pace-analysis/notes.md) · @明禄 GO4X4慢节奏为何不拖沓拉片分析 | 408.333s · 1280×720 | 100 | 4.083s | 0 | None | False | QwenWork抽样看图(笔记+原片分类确认) |
| [`2026-12-25_sfx-mask-vlog-teaser`](cases/2026-12-25_sfx-mask-vlog-teaser/notes.md) · @两个达不溜 音效蒙版旅行Vlog预告 | 24.133s · 1280×720 | 34 | 0.71s | 0 | 123.0 | True | QwenWork抽样看图(遮罩转场帧确认) |
| [`2026-12-25_progressive-editing`](cases/2026-12-25_progressive-editing/notes.md) · 剪辑甜柚酱《视频节奏总是平？试试递增式剪辑》 | 32.133s · 1280×720 | 16 | 2.008s | 14 句，均 8.6 字 | 172.3 | False | 研数(全量看图16/16：storyboard+原尺寸4x4首帧拼图+讲解段细节拼图) |
| [`2026-12-25_info-density`](cases/2026-12-25_info-density/notes.md) · 剪辑甜柚酱《今天分享剪辑的底层原理：信息密度》 | 88.567s · 1280×720 | 53 | 1.671s | 59 句，均 8.1 字 | 99.4 | False | 研数(全量看图53/53：storyboard+原尺寸分组拼图+疑难镜放大拼图) |
| [`2026-12-25_opening-rhythm-curve`](cases/2026-12-25_opening-rhythm-curve/notes.md) · 剪辑甜柚《为啥你的视频一上来就被划走？问题不在技术，在开场节奏》 | 80.367s · 1280×720 | 47 | 1.71s | 0（--no-ocr，ASR未装） | None | False | QwenWork(分镜+文字卡放大复核：四法条目逐字核实) |
| [`2026-12-25_sfx-formula`](cases/2026-12-25_sfx-formula/notes.md) · 小柒教剪辑《一个万能音效公式搞定90%配乐衔接》 | 174.033s · 1280×720 | 63 | 2.762s | 0（--no-ocr，ASR未装） | None | False | QwenWork(10帧原尺寸逐字转录:#55公式/#61分类表/#40反例) |
| [`2026-12-25_annual-bgm`](cases/2026-12-25_annual-bgm/notes.md) · 小海《就用这首bgm作为我的年度总结》 | 25.118s · 1280×720 | 44（内容 43，末镜为平台片尾卡） | 0.513s | 花字6/标注6，无内容字幕 | 132.5 | True | QwenWork(分镜+看图核实：片尾卡剔除后重算，落半拍93%) |
| [`2026-12-25_three-openings`](cases/2026-12-25_three-openings/notes.md) · 陨辰 第38期：常见的三种开场效果 | 99.124s · 1280×720 | 29（内容 28，末镜平台卡） | 3.432s | 0（--no-ocr，ASR未装） | 127.6 | False | QwenWork(分镜逐字核实三法步骤+末镜3.00s片尾卡确认+引擎滤镜盘点) |
| [`2026-12-25_jianghu-mashup`](cases/2026-12-25_jianghu-mashup/notes.md) · 阿邦剪影《江湖多少事，尽付杯中酒》武侠混剪 | 33.367s · 1280×720 · 60fps | 50（内容 49，末镜平台卡） | 0.665s | 8 句 | 139.7 | True | QwenWork(分镜+末帧逐字确认平台卡+网格对齐复算) |
| [`2026-12-25_apple-watch-ad`](cases/2026-12-25_apple-watch-ad/notes.md) · Apple《别让懒拖后腿》Apple Watch S12 广告 | 33.035s · 1280×720 | 25（内容 24，末镜平台卡） | 1.250s | 0（无内容字幕） | None | False | QwenWork(原尺寸逐帧看图4帧推翻工具判定：工具99%合成→实为~90%实拍) |
| [`2026-12-25_updream-tvc-skill`](cases/2026-12-25_updream-tvc-skill/notes.md) · Sharkie AIGC《AI汽车TVC Skill + updream三编辑》 | 36.245s · 1280×720 · 60fps | 38（内容 37，末镜平台卡） | 0.897s | 0（--no-ocr） | 123.0 | False | QwenWork(看图证实：宣称的三功能无界面演示，仅文案主张) |
| [`2026-12-25_acepro3-hk`](cases/2026-12-25_acepro3-hk/notes.md) · 阿莫西木《带上Ace Pro 3去哪都能随时出片》香港旅拍 | 26.548s · 1280×720 | 36（内容 35，末镜疑似平台卡待确认） | 0.672s | 8 句，均 11.8 字 | 101.3 | True | QwenWork(数值复算证实否证已上线T01；末镜看图因429待补) |
| [`2026-12-25_guizhou-arc`](cases/2026-12-25_guizhou-arc/notes.md) · @噢耶《用一道圆弧，串起我的家乡贵州》 | 23.133s · 1280×720 | 40 | 0.578s | 0 | 107.7 | False | 研数(全量看图40/40：storyboard+原尺寸3列分组拼图) |
| [`2026-12-25_wuyuan-shaiqiu`](cases/2026-12-25_wuyuan-shaiqiu/notes.md) · @林千寻《在江西婺源，村里的人们把丰收晒成了一副秋日盛景》 | 97.217s · 1280×720 | 81 | 1.2s | 49 句，均 6.1 字 | 136.0 | False | 研数(全量看图81/81：storyboard+原尺寸3列分组拼图5组) |
| [`2026-12-25_gle-guizhou`](cases/2026-12-25_gle-guizhou/notes.md) · @长安范儿《黔山贵水，自由“奔驰”》全新长轴距GLE贵州自驾 | 287.267s · 1280×720 | 165 | 1.741s | 137 句，均 8.1 字 | 99.4 | False | 研数(全量看图165/165：storyboard+原尺寸3列分组拼图11组) |
| [`2026-12-25_xinjiang-kanye`](cases/2026-12-25_xinjiang-kanye/notes.md) · @Ace.《当神的孩子时隔一年 再踏入新疆》 | 23.375s · 1280×720 | 24 | 0.974s | 0 | 80.7 | False | 研数(全量看图24/24：storyboard+原尺寸3列分组拼图2组+7张单帧放大) |
| [`2026-12-25_cinematic-vlog`](cases/2026-12-25_cinematic-vlog/notes.md) · @余导爱拍片《电影感VLOG短视频拍摄技巧 全程干货欢迎收藏学习》 | 391.92s · 1280×720 | 131 | 2.992s | 0 | None | False | 研数：全量131/131(storyboard+原尺寸3列分组拼图4组+14张关键镜原尺寸放大) |
| [`2026-12-25_chongqing-monorail`](cases/2026-12-25_chongqing-monorail/notes.md) · @白鲸语蓝《镜头美学｜你也来重庆拍轻轨了吗？》 | 298.48s · 1280×720 | 33 | 9.045s | 138 句，均 10.5 字 | 139.7 | False | 研数：全量33/33(storyboard+原尺寸3列分组拼图1组+原尺寸2列放大拼图2组) |
| [`2026-12-25_shanhe-hike`](cases/2026-12-25_shanhe-hike/notes.md) · @索以出发《山河｜信号越少，世界越广》（HUAWEI WATCH Ultimate 2 品牌广告） | 151.433s · 1558×720 | 57 | 2.657s | 24 句，均 12.0 字 | 114.8 | False | 研数：全量57/57(storyboard+原尺寸3列分组拼图1组+原尺寸2列放大拼图3组) |
| [`2026-12-25_ahua-senses`](cases/2026-12-25_ahua-senses/notes.md) · @ahua《“这种感觉，是其他任何东西都给不了的。感官被打开的瞬间，就是我的旅行之最”》 | 29.717s · 720×720 | 43 | 0.691s | 23 句，均 13.7 字 | 161.5 | False | 研数：全量43/43(storyboard+原尺寸3列分组拼图3组) |
| [`2026-12-25_road-fork`](cases/2026-12-25_road-fork/notes.md) · @X小旭《故事停在路口，我们各自远游》 | 22.606s · 1280×720 | 37 | 0.611s | 0 | 132.5 | False | 研数：全量37/37(storyboard+原尺寸3列分组拼图1组+原尺寸2列放大拼图2组+7张原尺寸关键镜) |
| [`2026-12-25_gugong-liangjing`](cases/2026-12-25_gugong-liangjing/notes.md) · @宋南熙《用〈两京十五日〉的方式打开我的故宫之旅》 | 28.44s · 1280×720 | 43 | 0.661s | 3 句，均 9.7 字 | 123.0 | False | 研数：全量43/43(storyboard+原尺寸3列分组拼图1组+原尺寸2列放大拼图3组) |
| [`2026-12-25_houzhi-houjue`](cases/2026-12-25_houzhi-houjue/notes.md) · @失控的土豆《人生是一场巨大的后知后觉》 | 19.867s · 1280×720 | 41 | 0.485s | 0 | 121.6 | False | 研数：全量41/41(storyboard+原尺寸3列分组拼图1组+原尺寸2列放大拼图2组) |
| [`2026-12-25_three-layer-sfx`](cases/2026-12-25_three-layer-sfx/notes.md) · @猫皇教剪辑《拟声＋氛围＋环境，简单好用的三层音效法》 | 63.23s · 1280×720 | 23 | 2.749s | 33 句，均 9.2 字 | None | False | 研数：全量23/23(storyboard+原尺寸3列分组拼图1组) |
| [`2026-12-25_cedar-shed-suzhou`](cases/2026-12-25_cedar-shed-suzhou/notes.md) · @平江岸《用cedar shed的方式打开苏州园林》 | 16.64s · 1280×720 | 11 | 1.513s | 0 | 139.7 | True | 研数：全量11/11(storyboard+原尺寸3列分组拼图1组) |
| [`2026-12-25_liangshan-autumn`](cases/2026-12-25_liangshan-autumn/notes.md) · @阿卓志鸿《在这座山中，我寻到了凉山最美的秋天》 | 176.193s · 1280×720 | 34 | 5.182s | 20 句，均 8.1 字 | 136.0 | True | 研数：全量34/34(storyboard+原尺寸3列分组拼图1组+原尺寸2列放大拼图3组+12张原尺寸关键镜+开场0-11s逐秒帧) |
| [`2026-12-25_xian-snow`](cases/2026-12-25_xian-snow/notes.md) · @陈住气丨📸《五千年太近，五十年太远》（西安雪景） | 32.867s · 1280×720 | 41 | 0.802s | 23 句，均 3.9 字 | 117.5 | False | 研数：全量41/41(storyboard+原尺寸3列分组拼图1组+原尺寸2列放大拼图4组) |
| [`2026-12-25_chongqing-77`](cases/2026-12-25_chongqing-77/notes.md) · @Time时光《这里是重庆 献礼祖国77周年华诞》 | 230.02s · 1280×720 | 153 | 1.503s | 46 句，均 10.3 字 | 120.2 | False | 研数(全量看图153/153：storyboard+原尺寸3列分组拼图11组+关键帧放大；apply-review 已并入) |
| [`2026-12-25_free-soul`](cases/2026-12-25_free-soul/notes.md) · @马丁《喧哗的世俗怎能拦住自由得灵魂》 | 15.9s · 1276×718 | 21 | 0.757s | 0 | 147.7 | False | 研数(全量看图21/21：storyboard+原尺寸2列分组拼图3组+末镜逐帧放大定位平台卡；apply-review 已并入) |
| [`2026-12-25_mask-reverse`](cases/2026-12-25_mask-reverse/notes.md) · @低谷老己《每日剪辑技能打卡｜Day35 练习✨｜蒙版倒放卡点片头》 | 26.267s · 1280×720 | 18 | 1.459s | 0 | 107.7 | False | 研数(全量看图18/18：storyboard+原尺寸2列分组拼图2组+末镜提亮逐帧+蒙版运动12帧放大；apply-review 已并入) |
| [`2026-12-25_simple-clear`](cases/2026-12-25_simple-clear/notes.md) · @失控的土豆《喜欢简单的东西和清楚的感觉》 | 18.167s · 1280×720 | 27 | 0.673s | 0 | 136.0 | False | 研数(全量看图27/27：storyboard+原尺寸2列分组拼图3组+末镜提亮逐帧定位平台卡；apply-review 已并入) |
| [`2026-12-25_shenghuo-dongci`](cases/2026-12-25_shenghuo-dongci/notes.md) �� ʧ�ص������������Ǹ����ʡ� | 18.333s �� 1280��720 | 37 | 0.496s | 0 | 149.8 | False | QwenWork(������ͼ����) |
| [`2026-12-25_bgm-shangtou`](cases/2026-12-25_bgm-shangtou/notes.md) �� ���Ű��ҡ�����BGMҲ̫��ͷ�˰ɡ� | 21.4s �� 1280��720 | 27 | 0.793s | 0 | 166.7 | False | QwenWork(������ͼ����) |
| [`2026-12-25_mudanting-fantasy`](cases/2026-12-25_mudanting-fantasy/notes.md) �� tao.��Ϊ��»Ϊ���� һ���������ξ��� | 17.15s �� 720��960 | 17 | 1.009s | 0 | 147.7 | True | QwenWork(������ͼ����) |
| [`2026-12-26_jingtou-zujie-gongshi`](cases/2026-12-26_jingtou-zujie-gongshi/notes.md) �� С��̼�������ͷ��ӹ�ʽ�� | 66.667s �� 1280��720 | 42 | 1.587s | 12 �䣬�� 8.1 �� | 134.2 | False | QwenWork(������ͼ����) |
| [`2026-12-26_lvpai-kongjiezhou`](cases/2026-12-26_lvpai-kongjiezhou/notes.md) �� �ŵ��������͹ܴ������ļ������������� | 133.36s �� 1280��720 | 115 | 1.16s | 37 �䣬�� 9.3 �� | 178.2 | False | QwenWork(������ͼ����) |
| [`2026-12-26_yinyue-xianjie`](cases/2026-12-26_yinyue-xianjie/notes.md) �� ��Ů�������νӼ��ɡ�(��ӳPC��Ч��ѧ) | 167.233s �� 1280��720 | 56 | 2.986s | 27 �䣬�� 5.2 �� | None | False | QwenWork(������ͼ����) |
| [`2026-12-26_lvpai-yinxiao`](cases/2026-12-26_lvpai-yinxiao/notes.md) �� �ŵ��������͹ܷ����Ľ���ж�Ƭ��(����+��Ч��ѧ) | 188.633s �� 1280��720 | 118 | 1.599s | 35 �䣬�� 5 �� | 178.2 | False | QwenWork(������ͼ����) |
| [`2026-12-26_dianyinggan-jianji`](cases/2026-12-26_dianyinggan-jianji/notes.md) �� �ŵ���������Ӱ�м�����ÿһ֡���������ص����塷 | 59.24s �� 1280��720 | 52 | 1.139s | 0 | 152.0 | False | QwenWork(������ͼ����) |
| [`2026-12-26_shijianxian-fenxiang`](cases/2026-12-26_shijianxian-fenxiang/notes.md) �� �ŵ�����������֮��ʱ���߷�����(����ʱ���߽�ѧ) | 107.0s �� 720��1280 | 103 | 1.039s | 55 �䣬�� 9.3 �� | 178.2 | False | QwenWork(������ͼ����) |
| [`2026-12-26_dianyinggan-yinxiao`](cases/2026-12-26_dianyinggan-yinxiao/notes.md) �� �ŵ���������Ӱ����Ч������(�����ܽ�������ʾ��) | 28.84s �� 1280��720 | 25 | 1.154s | 4 �䣬�� 13 �� | 120.2 | False | QwenWork(������ͼ����) |
| [`2026-12-26_wangjiawei-kuaiqie`](cases/2026-12-26_wangjiawei-kuaiqie/notes.md) �� �ŵ���������Ƭ���ؽ��ࣺ������Ȼ�����������硷 | 15.04s �� 1280��720 | 16 | 0.94s | 3 �䣬�� 12.3 �� | 184.6 | False | QwenWork(������ͼ����) |
| [`2026-12-26_lizhi-xuanchuan`](cases/2026-12-26_lizhi-xuanchuan/notes.md) �� �ŵ���������־����Ƭ��(����ű������ܽῪ��ʾ��) | 90.44s �� 1280��720 | 62 | 1.459s | 18 �䣬�� 17.7 �� | 139.7 | False | QwenWork(������ͼ����) |
| [`2026-12-26_lvpai-kongjiezhou2`](cases/2026-12-26_lvpai-kongjiezhou2/notes.md) �� �ŵ����������ļ����������������п���ࡷv2 | 107.56s �� 1280��720 | 105 | 1.024s | 33 �䣬�� 13.7 �� | 178.2 | False | QwenWork(������ͼ����) |
| [`2026-12-26_lvpai-kuaijie3`](cases/2026-12-26_lvpai-kuaijie3/notes.md) �� �ŵ����������ļ��������������ؽ��ࡷ��������Ƭv3 | 18.8s �� 1280��720 | 15 | 1.253s | 0 | 103.4 | False | QwenWork(������ͼ����) |
| [`2026-12-26_dianyinggan-vlog`](cases/2026-12-26_dianyinggan-vlog/notes.md) �� ���ǵ����������ĳ���Ӱ��VLOG��(Ԥ��Ƭʽ������ѧ) | 30.66s �� 1280��720 | 52 | 0.59s | 7 �䣬�� 22.6 �� | 110.0 | True | QwenWork(������ͼ����) |
| [`2026-12-26_huiqie-jiqiao`](cases/2026-12-26_huiqie-jiqiao/notes.md) �� ��ӳ�������������ػ��м��ɡ�(������΢��ѧ) | 27.2s �� 1280��720 | 15 | 1.813s | 16 �䣬�� 8.8 �� | 136.0 | False | QwenWork(������ͼ����) |
| [`2026-12-26_jingmaishan-dianyinggan`](cases/2026-12-26_jingmaishan-dianyinggan/notes.md) �� ɽ���Ρ��´����´� ���������ڡ�(����ɽ+��鰵��) | 125.726s �� 960��720 | 88 | 1.429s | 3 �䣬�� 8 �� | 129.2 | False | QwenWork(������ͼ����) |
| [`2026-12-26_shijian-shiyongyi`](cases/2026-12-26_shijian-shiyongyi/notes.md) �� ʧ�ص�������ʱ���Ǹ�ӹҽ��(�վ���������Ƭ) | 23.767s �� 1280��720 | 56 | 0.424s | 3 �䣬�� 16.7 �� | 139.7 | False | QwenWork(������ͼ����) |
| [`2026-12-26_xingfu-wenti`](cases/2026-12-26_xingfu-wenti/notes.md) �� �|��ThonTs������ʲô���Ҹ�����(˫��������) | 38.333s �� 1280��720 | 17 | 2.255s | 9 �䣬�� 7.9 �� | 103.4 | False | QwenWork(������ͼ����) |
| [`2026-12-26_yangguang-tongkong`](cases/2026-12-26_yangguang-tongkong/notes.md) �� ʧ�ص�������������ͬ�Ҹ������ҵ�ͫ�ס�(���֭Ʒ��ֲ���) | 22.567s �� 1280��720 | 30 | 0.752s | 0 | 149.8 | False | QwenWork(������ͼ����) |
| [`2026-12-26_chongqing-night`](cases/2026-12-26_chongqing-night/notes.md) · @摄影师张坤琨《夜幕下的重庆，本来就是一座巨型露天片场》 | 49.533s · 1280×720 | 43 | 1.152s | 12 句，均 7.4 字 | 99.4 | False | 研数(全量看图43/43：storyboard+原尺寸2列分组拼图5组+取景器菜单/第22镜暗场/第42镜过曝/末镜平台卡放大；apply-review 已并入) |
| [`2026-12-26_footsteps-journey`](cases/2026-12-26_footsteps-journey/notes.md) · @阿燚不是焱《"脚下走过的每一步，便是我的旅途之最。"》 | 29.783s · 960×720 | 46 | 0.647s | 19 句，均 10.9 字 | 161.5 | False | 研数(全量看图46/46：storyboard+原尺寸4:3分组拼图5组；apply-review 已并入) |
| [`2026-12-26_shenghuo-lvdong`](cases/2026-12-26_shenghuo-lvdong/notes.md) · 失控的土豆《生活是一种律动》(自建节拍器空镜片) | 18.667s · 1280×720 | 39 | 0.479s | 0 | 82.0 | False | QwenWork(抽样看图复核) |
| [`2026-12-26_chuangketie`](cases/2026-12-26_chuangketie/notes.md) �� ʧ�ص�������ʱ���Ǿ޴�Ĵ�������(֡�����н��Ƭ) | 18.167s �� 1280��720 | 53 | 0.343s | 0 | 132.5 | False | QwenWork(������ͼ����) |
| [`2026-12-26_yizhen-bgm-qiluo`](cases/2026-12-26_yizhen-bgm-qiluo/notes.md) · 一帧《BGM起落点丨一次性学会音乐启停！》 | 102.133s · 1280×720 | 45 | 2.27s | 49 句，均 6.2 字 | 84.7 | False | WorkBuddy(抽样看图) |
| [`2026-12-26_yizhen-bgm-qiluo`](cases/2026-12-26_yizhen-bgm-qiluo/notes.md) · 一帧《BGM起落点丨一次性学会音乐启停！》 | 102.133s · 1280×720 | 45 | 2.27s | 49 句，均 6.2 字 | 84.7 | False | WorkBuddy(抽样看图) |
| [`2026-12-26_tiandao-sunflower`](cases/2026-12-26_tiandao-sunflower/notes.md) · 田导《Sunflower | 氛围感电影感》 | 22.88s · 960×720 | 28 | 0.817s | 0 | 178.2 | False | 抽样看图(QwenWork) |
| [`2026-12-26_yejianshanhe-audio`](cases/2026-12-26_yejianshanhe-audio/notes.md) · 烨见山河《音乐衔接与音频衔接技巧》 | 146.233s · 1280×720 | 46 | 3.179s | 21 句，均 8.2 字 | 126.0 | False | 抽样看图+逐字OCR |
| [`2026-12-26_john-vortex-depth`](cases/2026-12-26_john-vortex-depth/notes.md) · John.《漩涡吸入和纵深重建特效搭配》 | —s · — | 6 | —s | 0 | — | — | 全量看图 6/6 |
| [`2026-12-26_niandu-huigu-moban`](cases/2026-12-26_niandu-huigu-moban/notes.md) �� ��ѩ/����������2026��Ȼع��á�(��ӳģ������) | 21.317s �� 1280��720 | 22 | 0.969s | 0 | 184.6 | False | QwenWork(������ͼ����) |
| [`2026-12-26_ai-yunjing-5`](cases/2026-12-26_ai-yunjing-5/notes.md) �� �賿�����᰸��5���ر�AI�˾��ַ���(AI��ʾ������) | 44.367s �� 720��1280 | 11 | 4.033s | 27 �䣬�� 23.4 �� | 84.7 | False | QwenWork(ȫƬ��ͼ����) |
| [`2026-12-26_sankebanli-montage`](cases/2026-12-26_sankebanli-montage/notes.md) · 三颗板笠《生活才是最好的蒙太奇》 | 33.12s · 1280×720 | 24 | 1.38s | 9 句，均 8.7 字 | 105.5 | False | 抽样看图(QwenWork) |
| [`2026-12-27_travel-template`](cases/2026-12-27_travel-template/notes.md) · @初雪剪辑《加长版高级旅拍大片模板太治愈了》 | 77.933s · 1280×720 | 20 | 3.897s | 12 句，均 31.2 字 | 79.5 | False | 研数(全量看图20/20：storyboard+原尺寸2列分组拼图2组+第17镜17.05s内部10帧与62.7s斜向擦除8帧放大；apply-review 已并入) |
| [`2026-12-27_chazelle-whip`](cases/2026-12-27_chazelle-whip/notes.md) · @川树拍点啥《本周AI提示词【达米恩·查泽雷】极速甩镜》 | 50.067s · 1280×720 | 31 | 1.615s | 16 句，均 8.7 字 | 191.4 | False | 研数(全量看图31/31：storyboard+原尺寸2列分组拼图4组+shot_002/005/007/021/028/030原尺寸放大；apply-review 已并入) |
| [`2026-12-27_shenzhen-utopia`](cases/2026-12-27_shenzhen-utopia/notes.md) · @三颗板笠《深圳，也有属于自己的乌托邦~》 | 22.88s · 1280×720 | 37 | 0.618s | 0 | 120.2 | False | 研数(全量看图37/37：storyboard+原尺寸2列分组拼图5组+shot_009/030/033原尺寸放大+片尾逐帧；apply-review 已并入) |
| [`2026-12-27_yudao-vlog-tips`](cases/2026-12-27_yudao-vlog-tips/notes.md) · @余导爱拍片《电影感VLOG短视频拍摄技巧 全程干货欢迎收藏学习》 | 155.2s · 1280×720 | 68 | 2.282s | 34 句，均 8.3 字 | — | False | 研数(全量看图68/68：storyboard+原尺寸2列分组拼图9组+片尾逐帧；apply-review 已并入) |
| [`2026-12-28_shijing-ai`](cases/2026-12-28_shijing-ai/notes.md) · @Arvin Lab《诗经》 | 56.367s · 1280×720 | 21 | 2.684s | 45 句，均 12.5 字 | 90.7 | False | 研数(全量看图21/21：storyboard+原尺寸2列分组拼图3组+片尾逐帧RGB；apply-review 已并入) |
| [`2026-12-28_seaside-daze`](cases/2026-12-28_seaside-daze/notes.md) · @景空《人这辈子坐在海边发呆的时刻远没想象得多..》 | 30.364s · 1280×720 | 16 | 1.898s | 0 | 103.4 | False | 研数(全量看图16/16：storyboard+原尺寸2列分组拼图2组+片尾逐帧RGB；apply-review 已并入，1分歧不引用verdict) |
| [`2026-12-28_dali-slow`](cases/2026-12-28_dali-slow/notes.md) · @universe阿星《在大理，放慢脚步，让时光慢下来》 | 87.1s · 1094×720 | 79 | 1.102s | 24 句，均 5.6 字 | 172.3 | False | 研数(全量看图79/79：storyboard+原尺寸2列分组拼图10组+片尾84.50s帧与逐帧RGB；apply-review 已并入，7分歧不引用verdict) |
| [`2026-12-28_genie-memories`](cases/2026-12-28_genie-memories/notes.md) · @一斤斤《格聂回忆录》 | 148.22s · 1280×720 | 56 | 2.647s | 未测(--no-ocr) | 172.3 | False | 研数(全量看图56/56：storyboard+原尺寸2列分组拼图7组+片尾145.26s逐帧RGB；apply-review 已并入，1分歧不引用verdict) |
| [`2026-12-28_mangshi-coffee`](cases/2026-12-28_mangshi-coffee/notes.md) · @芒市文旅《芒市这家咖啡店，松弛感拉满了!》 | 32.6s · 960×720 | 39 | 0.836s | 未测(--no-ocr) | 129.2 | False | 研数(全量看图39/39：storyboard+原尺寸2列分组拼图5组+片尾29.60s逐帧RGB；apply-review 已并入) |
| [`2026-12-28_qilian-highland`](cases/2026-12-28_qilian-highland/notes.md) · @长安范儿《纵览高原，天境祁连》 | 244.7s · 1280×720 | 128 | 1.912s | 未测(--no-ocr) | 99.4 | False | 研数(全量看图128/128：storyboard+原尺寸2列分组拼图16组+27.90/240.80/241.70关键帧与逐帧RGB；apply-review 已并入，4分歧不引用verdict) |
| [`2026-12-29_chuxue-autumn-travel`](cases/2026-12-29_chuxue-autumn-travel/notes.md) · 初雪剪辑·秋日旅拍模板（短版快切） | 38.867s · 1280×720 | 22 | 1.767s | 13 句，均 21.5 字 | 114.8 | False | storyboard 22 镜 + 原尺寸帧 shot_008/011/018/019/022（抽样，非全量） |
| [`2026-12-29_ace-leica-cam`](cases/2026-12-29_ace-leica-cam/notes.md) · Ace.·微单形态徕卡运动相机（Ace Pro 3 北京秋日 showcase） | 26.5s · 1280×720 | 50 | 0.53s | 9 句，均 11.4 字 | 107.7 | False | storyboard 50 镜 + 原尺寸帧 scene_01_mid + shot_004/008/015/042/048/049/050（抽样，非全量） |
| [`2026-12-29_outier-rural-memory`](cases/2026-12-29_outier-rural-memory/notes.md) · Outier局外人·每段碎片都是零零散散的回忆（乡村生活记录） | 30.0s · 1276×718 | 32 | 0.938s | 0 | 166.7 | False | storyboard 32 镜 + 原尺寸帧 scene_01_mid/scene_02_mid + shot_004/019/024/031（抽样，非全量） |

## 未完成 / 待补跑

| 案例 | 状态 | 阻塞原因 | 补跑命令 |
|---|---|---|---|
| `2026-12-24_mixcut-113s` · @半宅.films 113s 混剪 | 半成品，仅有 `storyboard.jpg` | 先修 `stems.py` Windows 线程耗尽，二次 OCR 报 `bad allocation` | 加 `--no-ocr --workers 2` 重跑 `decompose` |

## 已提炼规律（按优先级）

| 规律 | 核心结论 | 来源案例 | 落地优先级 |
|---|---|---|---|
| [贯穿线索](patterns/narrative-thread.md) | 一条线索串全片，选镜与字幕共用 | shanxi-arch + hulunbuir-leba | P0 |
| [短句字幕](patterns/subtitle-short.md) | 中位 6–8 字、≤17 字、单行优先 | shanxi-arch + autoclip-baseline | P0 |
| [卡点网格](patterns/beat-grid.md) | 0.4/0.2/0.1s = 1/½/¼ 拍，锁 0.1s 网格 | xinjiang-86cuts | P0（卡点模式） |
| [实测与推断分离](patterns/evidence-first.md) | 实测/推断分栏，未测量显式标注 | 全部 3 例 | P0（决策报告） |
| [教程vs成片](patterns/tutorial-vs-film.md) | 先分类；教程的OCR/音效/来源判定不进成片基准 | memory-tutorial + ai-edit-fata + vlog-kadian | P1（拉片分流） |
| [节奏是曲线不是速度](patterns/pace-curve.md) | 镜长须随时间有方向地变化：开场递减(0.79→2.93s)+中段递增，反面是恒定 | opening-rhythm-curve + progressive-editing + go4x4 + info-density | P1（待拍板 T48） |
| [音效是 cue 不是 cut](patterns/sfx-placement.md) | 先跑 5 道闸门（语域/可读性/真转折/信息缺口/自检）；密度 ≤ 每 5–6s 1 cue；成片音效主要绑文字/大事件，不绑每一切点 | dianyinggan-yinxiao + lvpai-yinxiao + shanxi-arch + sfx-formula + 19素材反例 | P0（autoclip 音效判断） |

## 口径备忘（容易搞错的地方）

- `rea-video` 的 `verdict` 字段里「可能有 N 个音效卡在文字/贴纸出现上」是工具叙述口径，
  与 `packaging.sfx_anchored`（28 处）和 `audio.sfx.events`（44 处）**不是一回事**，引用时以 `facts.json` 拆分字段为准。
- `beat_synced_edit=False` 是整拍网格下的判定；极短镜卡点片可能锁在 **1/4 拍**上，
  必须另做网格搜索（见 `patterns/beat-grid.md`），不能直接照搬工具结论。
- 离线像素判「实拍/AI」在抖音转码片上不可靠，见 `patterns/evidence-first.md`。
