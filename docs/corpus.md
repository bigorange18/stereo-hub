# 语料总览

> 本页由 `scripts/build.py` 从 `data/kg.json` 自动生成，请勿手工编辑。

**104 篇**纳入文献：事件相机立体 67 篇、时序 / 视频立体 37 篇，覆盖 2016–2026 年；381 条文献间引用；46 篇有全文。

## 一眼看数

| 项目 | 数值 |
|:---|---:|
| 纳入文献 | 104 |
| 　事件相机立体 | 67 |
| 　时序 / 视频立体 | 37 |
| 文献间引用边 | 381 |
| 外部奠基文献 | 60（缺口 6） |
| 数据集 / 方法族 | 14 / 8 |
| 有全文 | 46 |
| 未标注主族 | 26 |
| 缺出处 | 2 |
| 语料内被引 | 平均 3.7 · 中位 1.0 · 最高 30 |
| 年份分布 | 15 篇集中在 2026 |

## 年份 × 线索

| 年份 | 事件 | 时序 | 合计 |
|:---|---:|---:|---:|
| 2016 | 3 | 8 | 11 |
| 2017 | 6 | 4 | 10 |
| 2018 | 6 | 5 | 11 |
| 2019 | 6 | 2 | 8 |
| 2020 | 1 | — | 1 |
| 2021 | 6 | 1 | 7 |
| 2022 | 10 | 2 | 12 |
| 2023 | 4 | 3 | 7 |
| 2024 | 4 | 4 | 8 |
| 2025 | 10 | 4 | 14 |
| 2026 | 11 | 4 | 15 |
| **合计** | 67 | 37 | 104 |

## 方法族分布（按主族）

| 方法族 | 中文 | 篇数 | 占比 |
|:---|---:|---:|---:|
| event-only | 事件专用 | 5 | 5% |
| real-time / efficient | 实时 / 高效 | 20 | 19% |
| recurrent/temporal fusion | 时序 / 循环融合 | 15 | 14% |
| event–frame fusion | 事件–帧融合 | 13 | 12% |
| spiking/neuromorphic hardware | 脉冲 / 神经形态 | 13 | 12% |
| cost volume / 3D CNN | 代价体 / 3D CNN | 5 | 5% |
| self/semi-supervised | 自 / 半监督 | 5 | 5% |
| zero-shot / generalization | 零样本 / 泛化 | 2 | 2% |
| **未标注** | — | 26 | 25% |

## 数据集提及

| 数据集 | 提及篇数 |
|:---|---:|
| {'id': 'DSEC', 't': 'DSEC', 'c': 10} | 10 |
| {'id': 'MVSEC', 't': 'MVSEC', 'c': 6} | 6 |
| {'id': 'KITTI', 't': 'KITTI', 'c': 4} | 4 |
| {'id': 'Event Camera Dataset', 't': 'Event Camera Dataset', 'c': 3} | 3 |
| {'id': 'KITTI 2015', 't': 'KITTI 2015', 'c': 3} | 3 |
| {'id': 'SceneFlow', 't': 'SceneFlow', 'c': 2} | 2 |
| {'id': 'Sintel', 't': 'Sintel', 'c': 2} | 2 |
| {'id': 'Middlebury', 't': 'Middlebury', 'c': 2} | 2 |
| {'id': 'SPECTRA', 't': 'SPECTRA', 'c': 1} | 1 |
| {'id': 'M3ED', 't': 'M3ED', 'c': 1} | 1 |
| {'id': 'nuScenes', 't': 'nuScenes', 'c': 1} | 1 |
| {'id': 'TartanAir', 't': 'TartanAir', 'c': 1} | 1 |
| {'id': 'KITTI 2012', 't': 'KITTI 2012', 'c': 1} | 1 |
| {'id': 'VECtor', 't': 'VECtor', 'c': 1} | 1 |

> 仅统计摘要 / 标签中明确出现的数据集，多数论文未点名，因此这是下界。

## 高被引 Top 20（按语料内被引）

| # | 编号 | 年份 | 标题 | 出处 | 被引 | 引文 |
|:---|---:|---:|---:|---:|---:|---:|
| 1 | p182 | 2018 | The Multivehicle Stereo Event Camera Dataset: An Event Camera Dataset for 3D Perception | IEEE Robotics and Automation Letters | 30 | 2 |
| 2 | p127 | 2021 | Event-Intensity Stereo: Estimating Depth by the Best of Both Worlds | IEEE/CVF International Conference on Computer Vision (ICCV) | 24 | 6 |
| 3 | p205 | 2016 | A Large Dataset to Train Convolutional Networks for Disparity, Optical Flow, and Scene Flow Estimation | IEEE Computer Society Conference on Computer Vision and Pattern… | 24 | 0 |
| 4 | p104 | 2022 | Discrete time convolution for fast event-based stereo | IEEE Computer Society Conference on Computer Vision and Pattern… | 21 | 5 |
| 5 | p118 | 2022 | Stereo Depth from Events Cameras: Concentrate and Focus on the Future | IEEE Computer Society Conference on Computer Vision and Pattern… | 21 | 6 |
| 6 | p125 | 2021 | Deep Event Stereo Leveraged by Event-to-Image Translation | Proceedings of the AAAI Conference on Artificial Intelligence | 18 | 6 |
| 7 | p185 | 2017 | A spiking neural network model of 3D perception for event-based neuromorphic stereo vision systems | Scientific Reports | 18 | 0 |
| 8 | p194 | 2017 | Event-Based Stereo Depth Estimation Using Belief Propagation | Frontiers in Neuroscience | 14 | 0 |
| 9 | p203 | 2017 | Spiking Cooperative Stereo-Matching at 2 ms Latency with Neuromorphic Hardware | Lecture notes in computer science | 14 | 0 |
| 10 | p106 | 2022 | Event-Image Fusion Stereo Using Cross-Modality Feature Propagation | Proceedings of the AAAI Conference on Artificial Intelligence | 12 | 5 |
| 11 | p200 | 2017 | Improved Cooperative Stereo Matching for Dynamic Vision Sensors with Ground Truth Evaluation | IEEE/CVF Conference on Computer Vision and Pattern Recognition … | 12 | 0 |
| 12 | p210 | 2016 | Context-aware event-driven stereo matching | Proceedings - International Conference on Image Processing | 11 | 0 |
| 13 | p152 | 2019 | Neuromorphic Stereo Vision: A Survey of Bio-Inspired Sensors and Algorithms | Frontiers in Neurorobotics | 10 | 7 |
| 14 | p163 | 2018 | A Low Power, High Throughput, Fully Event-Based Stereo System | IEEE Computer Society Conference on Computer Vision and Pattern… | 10 | 5 |
| 15 | p95 | 2023 | TemporalStereo: Efficient Spatial-Temporal Stereo Matching Network | IEEE/RSJ International Conference on Intelligent Robots and Sys… | 9 | 2 |
| 16 | p100 | 2023 | Two-stage cross-fusion network for stereo event-based depth estimation | Expert Systems with Applications | 8 | 10 |
| 17 | p68 | 2024 | Event-Based Stereo Depth Estimation by Temporal-Spatial Context Learning | IEEE Signal Processing Letters | 7 | 5 |
| 18 | p201 | 2017 | Robust Dense Depth Maps Generations from Sparse DVS Stereos | British Machine Vision Conference (BMVC) | 7 | 0 |
| 19 | p77 | 2024 | Stereo Matching in Time: 100+ FPS Video Stereo Matching for Extended Reality | IEEE Winter Conference on Applications of Computer Vision | 6 | 3 |
| 20 | p96 | 2023 | Temporally Consistent Online Depth Estimation in Dynamic Scenes | IEEE Winter Conference on Applications of Computer Vision | 6 | 1 |

## 全量清单

| 编号 | 年份 | 线索 | 标题 | 出处 | 主族 | 被引 | 引文 | 全文 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| p1 | 2026 | 事件 | A Variational Neural-Field Interpretation of the Stereo-CeNN Architecture in Light of Disparity-Tuned Cortical Organization | AI | untagged | 0 | 0 |  |
| p3 | 2026 | 事件 | Bidirectional Cross-Modal Prompting for Event-Frame Asymmetric Stereo | arXiv | event–frame fusion | 0 | 15 | ✓ |
| p4 | 2026 | 事件 | Cooking Beyond Frames: A Stereo Event Camera Dataset in the Kitchen | Lecture notes in computer science | event-only | 0 | 2 | ✓ |
| p5 | 2026 | 时序 | DEQ-Stereo: Deep Euilibrium Video Stereo Matching via Adaptive Convergence | arXiv | untagged | 0 | 6 | ✓ |
| p9 | 2026 | 事件 | Efficient Joint Estimation of Optical Flow and Stereo Disparity With Event Cameras | IEEE Robotics and Automation Letters | real-time / efficient | 0 | 4 |  |
| p11 | 2026 | 时序 | Enhancing Global Awareness for Temporal Stereo Matching | International Conference on Digital Image Processing an… | untagged | 0 | 4 |  |
| p12 | 2026 | 事件 | Event-Image Deep Stereo Using Multi-Scale Cross Modal Attention | Proceedings - International Conference on Image Process… | event–frame fusion | 0 | 6 |  |
| p13 | 2026 | 事件 | FALCON: Fast Adaptive Lightweight Computation of Intensities and Events for Depth Estimation | — | real-time / efficient | 0 | 13 |  |
| p19 | 2026 | 时序 | Leveraging Spatiotemporal Cues for Self-Supervised Stereo Depth Estimation in Endoscopic Videos | IEEE Transactions on Medical Imaging | self/semi-supervised | 0 | 0 |  |
| p20 | 2026 | 时序 | Match Stereo Videos via Bidirectional Alignment | IEEE Transactions on Pattern Analysis and Machine Intel… | untagged | 1 | 7 | ✓ |
| p26 | 2026 | 事件 | SpikeStereoNet: A Brain-Inspired Framework for Stereo Depth Estimation from Spike Streams | International Conference on Learning Representations | spiking/neuromorphic hardware | 0 | 5 | ✓ |
| p27 | 2026 | 事件 | Toward Ultrafast Depth Sensing via Active Event-Based Stereo Vision | IEEE Transactions on Pattern Analysis and Machine Intel… | cost volume / 3D CNN | 1 | 21 | ✓ |
| p28 | 2026 | 事件 | Towards Event‐Based Stereo Depth Estimation at Millisecond Resolution | IET Image Processing | recurrent/temporal fusion | 0 | 10 |  |
| p29 | 2026 | 事件 | Unleashing the Potential of Event-Based Stereo via Coarse-to-Fine Bio-Inspired Regression | — | event-only | 0 | 10 | ✓ |
| p30 | 2026 | 事件 | Vacant-Event-Centric (VEC) Stereo Depth Estimation System | IEEE/ASME International Conference on Advanced Intellig… | real-time / efficient | 0 | 3 |  |
| p33 | 2025 | 事件 | Active Event-based Stereo Vision | IEEE Computer Society Conference on Computer Vision and… | real-time / efficient | 4 | 0 | ✓ |
| p34 | 2025 | 时序 | An Efficient Pipeline Architecture Based on Spatio-Temporal Stereo Matching for Free-Pose 3-D Facial Measurement | IEEE Transactions on Instrumentation and Measurement | spiking/neuromorphic hardware | 0 | 0 |  |
| p38 | 2025 | 事件 | DERD-Net: Learning Depth from Event-based Ray Densities | neural information processing systems | cost volume / 3D CNN | 1 | 9 | ✓ |
| p40 | 2025 | 事件 | EMatch: A Unified Framework for Event-Based Optical Flow and Stereo Matching | IEEE/CVF International Conference on Computer Vision (I… | recurrent/temporal fusion | 5 | 7 | ✓ |
| p44 | 2025 | 事件 | Event-Based Stereo Depth Estimation With Motion Guidance and Left–Right Consistency | IEEE Transactions on Instrumentation and Measurement | event–frame fusion | 3 | 8 | ✓ |
| p45 | 2025 | 事件 | Event-Based Stereo Depth Estimation: A Survey | IEEE Transactions on Pattern Analysis and Machine Intel… | real-time / efficient | 5 | 34 | ✓ |
| p46 | 2025 | 事件 | Event-Driven 3D Perception Method Based on Spiking Neural Network with Enhanced Dynamics | International Conference on Machine Manufacturing and I… | spiking/neuromorphic hardware | 0 | 1 |  |
| p48 | 2025 | 事件 | Learning Motion and Disparity Prior for Event-based Stereo | International Conference on Automation, Control and Rob… | self/semi-supervised | 0 | 5 |  |
| p51 | 2025 | 时序 | PPMStereo: Pick-and-Play Memory Construction for Consistent Dynamic Stereo Matching | neural information processing systems | recurrent/temporal fusion | 0 | 5 | ✓ |
| p53 | 2025 | 事件 | SPECTRA: Synchronized Stereo Event-Camera Driving Dataset for Diverse Perception Tasks | HAL | real-time / efficient | 0 | 0 |  |
| p56 | 2025 | 时序 | Stereo Any Video: Temporally Consistent Stereo Matching | IEEE/CVF International Conference on Computer Vision (I… | zero-shot / generalization | 2 | 7 | ✓ |
| p57 | 2025 | 时序 | Stereo4D: Learning How Things Move in 3D from Internet Stereo Videos | IEEE Computer Society Conference on Computer Vision and… | zero-shot / generalization | 0 | 4 | ✓ |
| p58 | 2025 | 事件 | Temporal Stereo Matching From Event Cameras via Joint Learning With Stereoscopic Flow | IEEE Transactions on Pattern Analysis and Machine Intel… | recurrent/temporal fusion | 0 | 7 | ✓ |
| p60 | 2025 | 事件 | URNet: uncertainty-aware refinement network for event-based stereo depth estimation | Visual Intelligence | real-time / efficient | 0 | 4 | ✓ |
| p63 | 2024 | 时序 | A Flexible Recursive Network for Video Stereo Matching Based on Residual Estimation | arXiv | recurrent/temporal fusion | 0 | 0 | ✓ |
| p64 | 2024 | 事件 | Depth cue fusion for event-based stereo depth estimation | Information Fusion | event-only | 1 | 11 |  |
| p65 | 2024 | 事件 | Depth from Asymmetric Frame-Event Stereo: A Divide-and-Conquer Approach | IEEE Winter Conference on Applications of Computer Visi… | event–frame fusion | 5 | 9 | ✓ |
| p68 | 2024 | 事件 | Event-Based Stereo Depth Estimation by Temporal-Spatial Context Learning | IEEE Signal Processing Letters | recurrent/temporal fusion | 7 | 5 |  |
| p69 | 2024 | 事件 | Event-intensity Stereo with Cross-modal Fusion and Contrast | IEEE/RSJ International Conference on Intelligent Robots… | event–frame fusion | 0 | 7 |  |
| p70 | 2024 | 时序 | Focus on your Geometry: Exploiting the Potential of Multi-Frame Stereo Depth Estimation Pre-training for 3D Object Detection | International Joint Conference on Neural Networks (IJCN… | recurrent/temporal fusion | 0 | 0 |  |
| p74 | 2024 | 时序 | Match-Stereo-Videos: Bidirectional Alignment for Consistent Dynamic Stereo Matching | Lecture notes in computer science | untagged | 5 | 5 | ✓ |
| p77 | 2024 | 时序 | Stereo Matching in Time: 100+ FPS Video Stereo Matching for Extended Reality | IEEE Winter Conference on Applications of Computer Visi… | real-time / efficient | 6 | 3 | ✓ |
| p91 | 2023 | 事件 | Frame of Events: A Low-latency Resource-efficient Approach for Stereo Depth Maps | International Conference on Automation, Robotics and Ap… | event–frame fusion | 0 | 0 |  |
| p92 | 2023 | 事件 | Learning Adaptive Dense Event Stereo from the Image Domain | IEEE Computer Society Conference on Computer Vision and… | self/semi-supervised | 5 | 8 | ✓ |
| p93 | 2023 | 时序 | Recurrent convolutional model based on gated spiking neural P system for stereo matching networks | Applied Intelligence | recurrent/temporal fusion | 0 | 1 |  |
| p94 | 2023 | 事件 | Stereo Depth Estimation Based on Adaptive Stacks from Event Cameras | Annual Conference of the IEEE Industrial Electronics So… | real-time / efficient | 3 | 5 |  |
| p95 | 2023 | 时序 | TemporalStereo: Efficient Spatial-Temporal Stereo Matching Network | IEEE/RSJ International Conference on Intelligent Robots… | cost volume / 3D CNN | 9 | 2 | ✓ |
| p96 | 2023 | 时序 | Temporally Consistent Online Depth Estimation in Dynamic Scenes | IEEE Winter Conference on Applications of Computer Visi… | untagged | 6 | 1 | ✓ |
| p100 | 2023 | 事件 | Two-stage cross-fusion network for stereo event-based depth estimation | Expert Systems with Applications | untagged | 8 | 10 |  |
| p104 | 2022 | 事件 | Discrete time convolution for fast event-based stereo | IEEE Computer Society Conference on Computer Vision and… | real-time / efficient | 21 | 5 | ✓ |
| p106 | 2022 | 事件 | Event-Image Fusion Stereo Using Cross-Modality Feature Propagation | Proceedings of the AAAI Conference on Artificial Intell… | event–frame fusion | 12 | 5 |  |
| p107 | 2022 | 事件 | Event-based Stereo Depth Estimation from Ego-motion using Ray Density Fusion | arXiv | event-only | 0 | 2 | ✓ |
| p110 | 2022 | 事件 | Learning Local Event-based Descriptor for Patch-based Stereo Matching | Proceedings - IEEE International Conference on Robotics… | real-time / efficient | 3 | 7 |  |
| p111 | 2022 | 事件 | Learning Stereo Depth Estimation with Bio-Inspired Spike Cameras | IEEE International Conference on Multimedia and Expo (I… | event–frame fusion | 2 | 0 |  |
| p113 | 2022 | 时序 | Occlusion Robust Depth Estimation from Binocular Stereo Video | Mathematical Statistician and Engineering Applications | untagged | 0 | 0 | ✓ |
| p114 | 2022 | 事件 | Real-Time Hetero-Stereo Matching for Event and Frame Camera With Aligned Events Using Maximum Shift Distance | IEEE Robotics and Automation Letters | event–frame fusion | 3 | 6 |  |
| p116 | 2022 | 事件 | Self-Supervised Intensity-Event Stereo Matching | Journal of Imaging Science and Technology | event–frame fusion | 2 | 3 | ✓ |
| p117 | 2022 | 事件 | Spiking Cooperative Network Implemented on FPGA for Real-Time Event-Based Stereo System | IEEE Access | spiking/neuromorphic hardware | 2 | 4 |  |
| p118 | 2022 | 事件 | Stereo Depth from Events Cameras: Concentrate and Focus on the Future | IEEE Computer Society Conference on Computer Vision and… | event-only | 21 | 6 | ✓ |
| p119 | 2022 | 时序 | Stereo Video Depth Estimation Based on Disparity Map Propagation | IEEE International Conference on Recent Advances in Sys… | untagged | 0 | 0 |  |
| p120 | 2022 | 事件 | Unsupervised Deep Event Stereo for Depth Estimation | IEEE Transactions on Circuits and Systems for Video Tec… | self/semi-supervised | 6 | 9 |  |
| p121 | 2021 | 事件 | A Benchmark Environment for Neuromorphic Stereo Vision | Frontiers in Robotics and AI | spiking/neuromorphic hardware | 1 | 6 | ✓ |
| p122 | 2021 | 事件 | Accurate depth estimation from a hybrid event-RGB stereo setup | IEEE/RSJ International Conference on Intelligent Robots… | event–frame fusion | 4 | 3 |  |
| p125 | 2021 | 事件 | Deep Event Stereo Leveraged by Event-to-Image Translation | Proceedings of the AAAI Conference on Artificial Intell… | real-time / efficient | 18 | 6 |  |
| p126 | 2021 | 时序 | Dense spatio‐temporal stereo matching for intelligent driving systems | IET Image Processing | untagged | 0 | 2 |  |
| p127 | 2021 | 事件 | Event-Intensity Stereo: Estimating Depth by the Best of Both Worlds | IEEE/CVF International Conference on Computer Vision (I… | event–frame fusion | 24 | 6 | ✓ |
| p129 | 2021 | 事件 | STADIE-Net: Stagewise Disparity Estimation from Stereo Event-based Cameras | HAL | untagged | 0 | 0 |  |
| p130 | 2021 | 事件 | Stereo Hybrid Event-Frame (SHEF) Cameras for 3D Perception | IEEE/RSJ International Conference on Intelligent Robots… | event–frame fusion | 5 | 4 | ✓ |
| p133 | 2020 | 事件 | A Spike-Based Neuromorphic Architecture of Stereo Vision | Frontiers in Neurorobotics | spiking/neuromorphic hardware | 2 | 7 | ✓ |
| p142 | 2019 | 事件 | A spike-based neuromorphic stereo architecture for active vision | Zurich Open Repository and Archive (University of Zuric… | spiking/neuromorphic hardware | 0 | 0 |  |
| p145 | 2019 | 事件 | Creating an Obstacle Memory Through Event-Based Stereo Vision and Robotic Proprioception | IEEE International Conference on Automation Science and… | spiking/neuromorphic hardware | 0 | 4 |  |
| p146 | 2019 | 事件 | Event-Based Algorithms for Geometric Computer Vision | ScholarlyCommons (University of Pennsylvania) | self/semi-supervised | 0 | 0 |  |
| p151 | 2019 | 时序 | Multi-frame stereo matching with edges, planes, and superpixels | Image and Vision Computing | recurrent/temporal fusion | 0 | 0 |  |
| p152 | 2019 | 事件 | Neuromorphic Stereo Vision: A Survey of Bio-Inspired Sensors and Algorithms | Frontiers in Neurorobotics | spiking/neuromorphic hardware | 10 | 7 | ✓ |
| p155 | 2019 | 事件 | OpenCL-based FPGA accelerator for disparity map generation with stereoscopic event cameras | arXiv | spiking/neuromorphic hardware | 0 | 3 | ✓ |
| p157 | 2019 | 事件 | Stereo Event Lifetime and Disparity Estimation for Dynamic Vision Sensors | European Conference on Mobile Robots | untagged | 2 | 2 | ✓ |
| p160 | 2019 | 时序 | Using Temporal Correlation to Optimize Stereo Matching in Video Sequences | IEICE Transactions on Information and Systems | recurrent/temporal fusion | 0 | 2 |  |
| p163 | 2018 | 事件 | A Low Power, High Throughput, Fully Event-Based Stereo System | IEEE Computer Society Conference on Computer Vision and… | real-time / efficient | 10 | 5 |  |
| p165 | 2018 | 事件 | An Active Approach to Solving the Stereo Matching Problem using Event-Based Sensors | IEEE International Symposium on Circuits and Systems pr… | real-time / efficient | 3 | 1 |  |
| p168 | 2018 | 时序 | Disparity Map Algorithm Based on Edge Preserving Filter for Stereo Video Processing | Journal of Telecommunication Electronic and Computer En… | untagged | 0 | 0 | ✓ |
| p169 | 2018 | 时序 | Disparity estimation in stereo video sequence with adaptive spatiotemporally consistent constraints | The Visual Computer | untagged | 0 | 2 |  |
| p170 | 2018 | 事件 | Event-based stereo matching using semiglobal matching | International Journal of Advanced Robotic Systems | real-time / efficient | 4 | 2 |  |
| p173 | 2018 | 时序 | Fast spatio-temporal stereo matching method for omnidirectional images | International Conference on Wireless Networks and Mobil… | untagged | 1 | 1 |  |
| p174 | 2018 | 时序 | High-quality depth maps acquisition for RGB-D data | UTS ePRESS (University of Technology Sydney) | cost volume / 3D CNN | 0 | 0 | ✓ |
| p179 | 2018 | 事件 | Microsaccades for Neuromorphic Stereo Vision | Lecture notes in computer science | untagged | 5 | 1 |  |
| p180 | 2018 | 时序 | Open-World Stereo Video Matching with Deep RNN | Lecture notes in computer science | untagged | 5 | 1 | ✓ |
| p182 | 2018 | 事件 | The Multivehicle Stereo Event Camera Dataset: An Event Camera Dataset for 3D Perception | IEEE Robotics and Automation Letters | real-time / efficient | 30 | 2 | ✓ |
| p183 | 2018 | 事件 | Video Stereo Matching with Temporally Consistent Belief Propagation | IEEE International Conference on Multimedia and Expo (I… | recurrent/temporal fusion | 0 | 1 |  |
| p185 | 2017 | 事件 | A spiking neural network model of 3D perception for event-based neuromorphic stereo vision systems | Scientific Reports | spiking/neuromorphic hardware | 18 | 0 | ✓ |
| p187 | 2017 | 时序 | Adaptive spatiotemporal similarity measure for a consistent depth maps | International Conference on Computer Applications and I… | untagged | 0 | 0 |  |
| p191 | 2017 | 时序 | Disparity estimation in stereo videos using spatio-temporal disparity hyperplane models | IEEE International Conference on Acoustics Speech and S… | untagged | 1 | 0 |  |
| p194 | 2017 | 事件 | Event-Based Stereo Depth Estimation Using Belief Propagation | Frontiers in Neuroscience | recurrent/temporal fusion | 14 | 0 | ✓ |
| p195 | 2017 | 事件 | Event-driven stereo vision algorithm based on silicon retina sensors | International Conference Radioelektronika | spiking/neuromorphic hardware | 2 | 0 |  |
| p196 | 2017 | 时序 | Fast Multi-frame Stereo Scene Flow with Motion Segmentation | IEEE Computer Society Conference on Computer Vision and… | recurrent/temporal fusion | 1 | 1 | ✓ |
| p200 | 2017 | 事件 | Improved Cooperative Stereo Matching for Dynamic Vision Sensors with Ground Truth Evaluation | IEEE/CVF Conference on Computer Vision and Pattern Reco… | untagged | 12 | 0 |  |
| p201 | 2017 | 事件 | Robust Dense Depth Maps Generations from Sparse DVS Stereos | British Machine Vision Conference (BMVC) | real-time / efficient | 7 | 0 |  |
| p203 | 2017 | 事件 | Spiking Cooperative Stereo-Matching at 2 ms Latency with Neuromorphic Hardware | Lecture notes in computer science | spiking/neuromorphic hardware | 14 | 0 |  |
| p204 | 2017 | 时序 | Stereo matching with temporal consistency using an upright pinhole model | Illinois Digital Environment for Access to Learning and… | recurrent/temporal fusion | 0 | 0 | ✓ |
| p205 | 2016 | 时序 | A Large Dataset to Train Convolutional Networks for Disparity, Optical Flow, and Scene Flow Estimation | IEEE Computer Society Conference on Computer Vision and… | real-time / efficient | 24 | 0 | ✓ |
| p207 | 2016 | 事件 | Can Neuromorphic Computer Vision Inform Vision Science? Disparity Estimation as a Case Study | Purdue e-Pubs (Purdue University System) | real-time / efficient | 0 | 0 |  |
| p208 | 2016 | 时序 | Compressive temporal stereo-vision imaging | Imaging and Applied Optics | untagged | 0 | 0 |  |
| p209 | 2016 | 时序 | Consistent depth maps estimation from binocular stereo video sequence | Journal of Shanghai Jiaotong University (Science) | untagged | 0 | 0 |  |
| p210 | 2016 | 事件 | Context-aware event-driven stereo matching | Proceedings - International Conference on Image Process… | untagged | 11 | 0 |  |
| p211 | 2016 | 事件 | Event-based neuromorphic stereo vision | Zurich Open Repository and Archive (University of Zuric… | untagged | 0 | 0 |  |
| p213 | 2016 | 时序 | Fast spatio-temporal stereo matching for advanced driver assistance systems | Neurocomputing | untagged | 4 | 0 |  |
| p215 | 2016 | 时序 | Quality preserving depth estimation in sequential stereo images | Asia-Pacific Signal and Information Processing Associat… | recurrent/temporal fusion | 0 | 0 |  |
| p217 | 2016 | 时序 | Robust spatiotemporal stereo against image motion and temporal disparity variation | Electronics Letters | untagged | 0 | 0 |  |
| p218 | 2016 | 时序 | Temporal consistent stereo matching approach for road applications | IEEE/ACS International Conference on Computer Systems a… | real-time / efficient | 0 | 1 |  |
| p219 | 2016 | 时序 | Temporally coherent disparity maps using CRFs with fast 4D filtering | IPSJ Transactions on Computer Vision and Applications | cost volume / 3D CNN | 0 | 0 | ✓ |

## 待补

- 未标注主族（26 篇）：p1、p5、p11、p20、p74、p96、p100、p113、p119、p126、p129、p157、p168、p169、p173、p179、p180、p187、p191、p200、p208、p209、p210、p211、p213、p217
- 缺出处（2 篇）：p13、p29
- 出处过短、疑似脏数据：p1（'AI'）、p3（'arXiv'）、p5（'arXiv'）、p53（'HAL'）、p63（'arXiv'）、p107（'arXiv'）、p129（'HAL'）、p155（'arXiv'）
- 方法族为单标签主族；一篇文献可属于多个族，完整标签见 `data/kg.json` 的 `papers[].f`。
