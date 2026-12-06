# 里程碑时间线

> 本页由 `scripts/build.py` 从 `data/milestones.json` 自动生成，请勿手工编辑。

里程碑是**人工编排的判断**，不是检索结果：它回答「这条线索上，哪几步改变了此后大家做事的方式」。收录标准：提出新范式、提供长期基线、或开启一个新子方向；同一工作不重复收录。年份以正式发表为准，与 OpenAlex 元数据可能相差 1 年。

## 总览

| 项目 | 数值 |
|:---|---:|
| 节点 | 37 |
| 时代 | 6 个（1976–2026） |
| 技术线 | 通用双目 15；事件相机立体 11；时序 / 视频立体 5；传感器 / 硬件 2；数据集 / 基准 4 |
| 类型 | 算法 29；基准/评测 2；传感器 2；数据集 2；综述 2 |
| 关联语料内文献 | 8 / 37 个节点 |

技术线配色：`#0b63c5` 通用双目；`#475569` 事件相机立体；`#dc2626` 时序 / 视频立体；`#7c3aed` 传感器 / 硬件；`#059669` 数据集 / 基准。

## 1976–2003 · 奠基：协同优化与评测范式

从协同计算到图割、置信传播，加上 Middlebury 统一评测，立体匹配的问题定义与评价方式在此定型。

| 年份 | 里程碑 | 技术线 | 类型 | 为什么重要 | 关联 |
|:---|---:|---:|---:|---:|---:|
| 1976 | **协同计算视差**<br>Cooperative Computation of Stereo Disparity | 通用双目 | 算法 | 把立体匹配写成带平滑约束的全局能量最小化，用协同（cooperative）迭代求解，确立「优化 + 正则」的建模范式。 | `e617923` |
| 2001 | **图割近似能量最小化**<br>Fast approximate energy minimization via graph cuts | 通用双目 | 算法 | α-expansion 让网格 MRF 可解且近似最优，此后十年图割成为全局立体匹配的默认求解器。 | `e516773` |
| 2002 | **Middlebury 分类与评测**<br>A Taxonomy and Evaluation of Dense Two-Frame Stereo Correspondence Algorithms | 数据集 / 基准 | 基准/评测 | 把稠密双帧立体拆成代价计算 / 聚合 / 优化 / 细化四步，并给出公开榜单，成为社区共同语言。 | `e974755` |
| 2003 | **置信传播立体匹配**<br>Stereo matching using belief propagation | 通用双目 | 算法 | 把 BP 高效用于网格 MRF，与图割并列成为经典全局优化路线，影响后续所有消息传递类方法。 | `e646056` |

## 2004–2014 · 经典优化与事件传感器

SGM 让全局优化可工程化；DVS / DAVIS 把事件相机带进实验室；事件双目匹配与 KITTI 基准同时出现。

| 年份 | 里程碑 | 技术线 | 类型 | 为什么重要 | 关联 |
|:---|---:|---:|---:|---:|---:|
| 2008 | **半全局匹配 SGM**<br>Stereo Processing by Semiglobal Matching and Mutual Information | 通用双目 | 算法 | 用多方向一维动态规划近似二维全局优化，配互信息代价，在精度与速度间取得平衡，至今是工业与嵌入式的默认基线。 | `e248802` |
| 2008 | **DVS 事件相机**<br>A 128×128 120 dB 15 µs Latency Asynchronous Temporal Contrast Vision Sensor | 传感器 / 硬件 | 传感器 | 首个高集成度异步事件传感器：120 dB 动态范围、微秒级延迟、微瓦级功耗，是事件双目立体的硬件前提。 | `e574277` |
| 2011 | **异步事件双目匹配**<br>Asynchronous Event-Based Binocular Stereo Matching | 事件相机立体 | 算法 | 在事件域直接做双目匹配与视差估计，证明事件流可用于立体，是事件立体的早期范式。 | `e989767` |
| 2012 | **KITTI 立体基准**<br>Are we ready for autonomous driving? The KITTI vision benchmark suite | 数据集 / 基准 | 基准/评测 | 车载双目 + LiDAR 真值，把评测从实验室搬到真实道路；KITTI 2012 / 2015 随后成为深度立体的标准榜单。 | `e066425` |
| 2013 | **异步协同事件立体**<br>Asynchronous Stereo Vision for Event-Driven Dynamic Stereo Sensor Using an Adaptive Coope… | 事件相机立体 | 算法 | 用自适应协同策略处理异步事件双目，是神经形态立体在 2010 年代的代表性系统工作。 | `e311953` |
| 2014 | **DAVIS 混合传感器**<br>A 240 × 180 130 dB 3 µs Latency Global Shutter Spatiotemporal Vision Sensor | 传感器 / 硬件 | 传感器 | 同像素同时输出事件与灰度帧，让「事件辅助帧立体」与 event–frame 融合成为可实验的路线。 | `e948248` |

## 2015–2017 · 深度学习起步

CNN 取代手工匹配代价，可微代价体出现；事件侧 EMVS 把事件几何推进到三维重建。

| 年份 | 里程碑 | 技术线 | 类型 | 为什么重要 | 关联 |
|:---|---:|---:|---:|---:|---:|
| 2015 | **CNN 学习匹配代价**<br>Computing the stereo matching cost with a convolutional neural network | 通用双目 | 算法 | 首次用 CNN 替代手工匹配代价（SGM、绝对差），标志深度学习正式进入立体匹配。 | `e041313` |
| 2015 | **FlowNet 端到端光流**<br>FlowNet: Learning Optical Flow with Convolutional Networks | 时序 / 视频立体 | 算法 | 端到端回归稠密位移，验证相关层与全卷积结构；光流与立体同属稠密匹配，其网络设计被后续立体工作直接借用。 | `e651262` |
| 2016 | **SceneFlow / DispNet**<br>A Large Dataset to Train Convolutional Networks for Disparity, Optical Flow, and Scene Fl… | 数据集 / 基准 | 数据集 | 合成大规模双目 + 光流 + 场景流数据并给出 DispNet 端到端回归，解决深度立体的训练数据瓶颈。 | `p205` |
| 2016 | **高效端到端立体网络**<br>Efficient Deep Learning for Stereo Matching | 通用双目 | 算法 | 相关层 + 内积 + 少参数直接回归视差，证明无需 3D 卷积也能学习立体，是 GC-Net 之前的重要过渡。 | `e384215` |
| 2017 | **GC-Net 可微代价体**<br>End-to-End Learning of Geometry and Context for Deep Stereo Regression | 通用双目 | 算法 | 构建 3D 代价体并用 soft-argmin 可微回归视差，确立「代价体 + 3D 卷积 + 回归」的深度立体范式。 | `e231069` |
| 2017 | **事件多视图立体 EMVS**<br>EMVS: Event-Based Multi-View Stereo—3D Reconstruction with an Event Camera in Real-Time | 事件相机立体 | 算法 | 把事件沿视线反投影到体素栅格再融合，实现事件相机实时稠密三维重建，是事件几何的里程碑。 | `e800299` |

## 2018–2020 · 深度代价体与事件立体成熟

PSMNet / GA-Net 确立深度立体的工程基线；事件立体进入实时与半稠密；RAFT 带来迭代细化范式。

| 年份 | 里程碑 | 技术线 | 类型 | 为什么重要 | 关联 |
|:---|---:|---:|---:|---:|---:|
| 2018 | **PSMNet 金字塔代价体**<br>Pyramid Stereo Matching Network | 通用双目 | 算法 | 空间金字塔池化 + 堆叠沙漏 3D CNN，在 KITTI 上大幅领先，长期作为深度立体基线。 | `e619659` |
| 2018 | **实时同步事件双目**<br>Realtime Time Synchronized Event-Based Stereo | 事件相机立体 | 算法 | 把 EMVS 思路实时化，用时间同步的事件对做稠密深度，事件立体开始走向在线系统。 | `e181989` |
| 2018 | **双目事件半稠密重建**<br>Semi-dense 3D Reconstruction with a Stereo Event Camera | 事件相机立体 | 算法 | 用双目事件相机做半稠密深度与重建，把事件立体从稀疏特征推进到准稠密几何。 | `e478207` |
| 2019 | **GA-Net 引导聚合**<br>GA-Net: Guided Aggregation Net for End-To-End Stereo Matching | 通用双目 | 算法 | 用半全局与局部引导聚合替代部分 3D 卷积，在精度与显存 / 速度间取得更好平衡，影响后续实时立体设计。 | `e813711` |
| 2019 | **事件序列嵌入稠密立体**<br>Learning an Event Sequence Embedding for Dense Event-Based Deep Stereo | 事件相机立体 | 算法 | 把事件序列嵌入为可学习表示并端到端回归稠密视差，开启事件立体的深度学习路线。 | `e462813` |
| 2020 | **RAFT 全对相关迭代**<br>RAFT: Recurrent All-Pairs Field Transforms for Optical Flow | 时序 / 视频立体 | 算法 | 全对相关体 + 循环迭代细化取代一次前向回归，成为光流新范式，并直接启发 RAFT-Stereo。 | `e908659` |
| 2020 | **AANet 自适应聚合**<br>AANet: Adaptive Aggregation Network for Efficient Stereo Matching | 通用双目 | 算法 | 尺度内相关 + 可变形与稀疏点聚合，去掉 3D 卷积仍保持精度，推动实时立体落地。 | `e514115` |
| 2020 | **事件视觉综述**<br>Event-Based Vision: A Survey | 事件相机立体 | 综述 | 系统梳理事件相机的成像模型、算法族与数据集，成为事件视觉（含事件立体）的标准参考。 | `e838455` |

## 2021–2023 · 时序化、事件数据集与鲁棒性

事件双目有了 DSEC 与系统综述；RAFT-Stereo / IGEV 刷新精度；DTC / EIS 解决实时与互补；时序立体成型。

| 年份 | 里程碑 | 技术线 | 类型 | 为什么重要 | 关联 |
|:---|---:|---:|---:|---:|---:|
| 2021 | **DSEC 车载事件双目数据集**<br>DSEC: A Stereo Event Camera Dataset for Driving Scenarios | 数据集 / 基准 | 数据集 | 真实驾驶场景的双目事件 + 帧 + LiDAR 真值，提供高分辨率评测，成为事件立体最常用基准。 | `e205958` |
| 2021 | **RAFT-Stereo 迭代立体**<br>RAFT-Stereo: Multilevel Recurrent Field Transforms for Stereo Matching | 通用双目 | 算法 | 把 RAFT 的多级循环细化带入立体，在多个基准领先，成为 2020 年代强基线。 | `e265017` |
| 2021 | **事件–强度双目 EIS**<br>Event-Intensity Stereo: Estimating Depth by the Best of Both Worlds | 事件相机立体 | 算法 | 让事件与灰度帧各取所长做深度，是 event–frame 融合路线的代表工作。 | `p127` |
| 2022 | **离散时间卷积事件立体**<br>Discrete time convolution for fast event-based stereo | 事件相机立体 | 算法 | 用离散时间卷积替代稠密相关体，在保持精度的同时显著提速，解决事件立体的实时性瓶颈。 | `p104` |
| 2022 | **CREStereo 级联循环鲁棒立体**<br>Practical Stereo Matching via Cascaded Recurrent Network with Adaptive Correlation | 通用双目 | 算法 | 级联循环网络 + 自适应相关，面向真实场景的鲁棒与域泛化，MIDDLEBURY / ETH3D / KITTI 同时领先。 | `e871721` |
| 2023 | **IGEV 迭代几何编码体**<br>Iterative Geometry Encoding Volume for Stereo Matching | 通用双目 | 算法 | 几何编码体 + 迭代更新，取代 3D CNN 代价体，在多个基准刷新精度并成为常用基线。 | `e071550` |
| 2023 | **TemporalStereo 时空立体**<br>TemporalStereo: Efficient Spatial-Temporal Stereo Matching Network | 时序 / 视频立体 | 算法 | 把视频时序信息引入立体匹配，在效率与一致性上优于逐帧方法，推动时序立体成为独立方向。 | `p95` |

## 2024–2026 · 基础模型、零样本与神经场

基础模型与零样本迁移成为主线；视频一致性被显式建模；事件–帧非对称与提示学习出现。

| 年份 | 里程碑 | 技术线 | 类型 | 为什么重要 | 关联 |
|:---|---:|---:|---:|---:|---:|
| 2024 | **动态视频立体双向对齐**<br>Match-Stereo-Videos: Bidirectional Alignment for Consistent Dynamic Stereo Matching | 时序 / 视频立体 | 算法 | 双向对齐 + 时序一致性约束，针对动态场景的视频立体，是时序立体在动态场景的代表作。 | `p74` |
| 2024 | **Selective-Stereo 频域选择**<br>Selective-Stereo: Adaptive Frequency Information Selection for Stereo Matching | 通用双目 | 算法 | 在频域自适应选择信息，兼顾精度与跨域鲁棒性，是鲁棒立体的代表工作。 | `e754131` |
| 2025 | **FoundationStereo 零样本立体**<br>FoundationStereo: Zero-Shot Stereo Matching | 通用双目 | 算法 | 大规模合成数据预训练 + 强泛化架构，把「基础模型 + 零样本」路线带入立体匹配。 | `e147880` |
| 2025 | **Stereo Any Video 时序一致**<br>Stereo Any Video: Temporally Consistent Stereo Matching | 时序 / 视频立体 | 算法 | 面向任意视频的时序一致立体，把零样本泛化与视频一致性结合，代表 2025 年的时序立体方向。 | `p56` |
| 2025 | **事件双目深度综述**<br>Event-Based Stereo Depth Estimation: A Survey | 事件相机立体 | 综述 | 首篇系统梳理事件双目深度的工作，给出分类、数据集与评测口径，标志该子方向形成独立文献体系。 | `p45` |
| 2026 | **事件–帧非对称提示立体**<br>Bidirectional Cross-Modal Prompting for Event-Frame Asymmetric Stereo | 事件相机立体 | 算法 | 用双向跨模态提示处理事件–帧非对称双目，代表 2026 年事件与帧融合、提示学习结合的新方向。 | `p3` |

## 维护

- 新增 / 调整节点：编辑 `data/milestones.json`，然后运行 `python scripts/build.py`；CI 会用 `--check` 校验页面与数据是否同步。
- 每个节点必须且只能引用一个 `ref`：`{"ext": "e123456"}` 指向 `data/kg.json` 的 `ext[]`，`{"paper": 42}` 指向 `papers[].i`。引用不存在的编号会让构建失败。
- 节点按年份升序排列，年份必须落在某个时代区间内；时代区间必须连续。
- 新增技术线时同步更新 `data/milestones.json` 的 `tracks`；页面图例会跟随数据变化。
