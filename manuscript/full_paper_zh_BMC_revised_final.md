# 面向小样本骨巨细胞瘤 X-ray ROI 分类的结构约束扩散增强内部评估研究

**English title:** Evaluation of structure-constrained diffusion augmentation for small-sample giant cell tumor X-ray ROI classification

## Abstract

**Background:** 骨巨细胞瘤（giant cell tumor of bone, GCT）X-ray 分类属于小样本专病医学影像问题。扩散模型可生成传统变换难以覆盖的外观变化，但合成图像的视觉质量或域相似性不必然转化为真实图像下游收益。本文将结构约束扩散增强定位为训练侧增强策略，并在固定图像级内部验证协议下评估其效用与边界。

**Methods:** 本研究使用公开去标识 BTXRD 骨肿瘤 X-ray 数据构建 ROI512 GCT-vs-Other 二分类任务。固定图像级划分为 train 72+72、validation 9+9 和 TEST 10+10。所有 synthetic、inpainting、copy-paste、DiffMix、QScore 和 DA-QScore 派生样本仅进入训练集；validation 和 TEST 始终为真实图像。结构约束合成基于 Stable Diffusion 1.5 与 ControlNet，以 ROI mask、病灶边界/轮廓和弱全局骨性上下文构建 v4 条件。主扩散集合 v4-51 来自 72 张训练侧候选，经研究者人工筛选并使用 AI 辅助整理或复核后保留 51 张。分类器为 ImageNet 初始化 ResNet18，使用随机种子 42、123 和 3407 重复训练并报告均值±标准差。比较方法包括 Real、StrongAug、Oversample25、ROI-CopyPaste25、v4-random25、v4-51 和 inpaint-selected25。

**Results:** 在内部真实图 TEST、固定阈值 0.5 下，v4-51 获得数值最高平均 PR-AUC（0.8961±0.0180），并与 inpaint-selected25 并列数值最高平均 ROC-AUC（0.8533±0.0115 与 0.8533±0.0252）。然而，Oversample25 获得数值最高 Accuracy（0.7833±0.0289）、F1（0.7776±0.0407）和 Sensitivity（0.7667±0.1155）。validation-calibrated threshold 敏感性分析显示工作点指标发生重排，v4-51 仍非数值最高 F1。full image、分割、low18/low36、filtered25、DAQ、ROI-DiffMix、P2/P3 和 SimCLR 等边界实验未形成稳定扩展证据。外部 v6 pilot 为小型 inference-only 负向探索，结果接近随机水平，提示外部泛化边界。

**Conclusions:** 在该固定 image-level internal validation 协议下，结构约束扩散增强在严格筛选与真实图 validation/TEST 约束下可为 GCT X-ray ROI crop 分类提供排序指标上的补充信号，但未在固定阈值 F1 或 Sensitivity 上超过 Oversample25。当前证据不支持扩散增强代替强非生成式增强，也不支持跨来源稳定迁移结论。后续研究需要更大规模、来源独立、具有患者或检查级映射的数据以及预设筛选审计。

## Keywords

Giant cell tumor of bone; X-ray; ROI crop; diffusion augmentation; ControlNet; small-sample classification; internal validation; synthetic-real gap

# Background

GCT 的影像学判断通常依赖病灶区域及其邻近骨性结构，因此病灶中心化 ROI crop 是骨肿瘤 X-ray 分类中的一个合理输入形式。本文使用 BTXRD 公开去标识骨肿瘤 X-ray 数据集构建 GCT-vs-Other ROI512 二分类任务，其中 GCT 为正类，Other 为固定 non-GCT 骨肿瘤图像集合[1–3]。该任务不是正常/异常分类，也不是良恶性分类，而是用于评估在专病小样本条件下，训练侧增强能否改善真实 ROI 图像上的内部判别能力。

小样本医学影像分类容易受到训练样本覆盖不足、类别不均衡、阈值选择和训练随机性的影响[4,5]。在此类任务中，数据增强的目标不是用合成数据取代真实医学图像，而是在不破坏标签语义的前提下扩大训练输入变化范围。传统几何/强度增强、过采样和 ROI 级 Copy-Paste 具有可控、可复现、不引入独立生成域等优点，因此它们应作为生成式增强的强基线，而非弱对照[6–10,19,20]。

扩散模型及潜空间扩散模型为合成医学图像提供了新的技术路径，ControlNet 等条件控制方法进一步允许边缘、掩膜或轮廓等空间条件参与生成过程[11–14]。在医学图像增强中，相关研究包括扩散模型综述和文本/结构引导扩散增强用于分割任务的代表性工作[15,16]。这些文献说明了扩散增强的潜力，但不能直接作为 GCT X-ray ROI 分类有效性的证据。医学合成数据仍可能存在伪影、结构漂移、标签语义错配和 synthetic-real gap；因此，合成样本是否有用必须通过真实 validation/TEST 下游表现检验[17,18]。

本文的研究问题是：在严格 train-only synthetic / real-only validation-test 协议下，结构约束扩散增强是否能改善 GCT-vs-Other ROI crop 分类，以及这种改善体现在哪类指标上。我们将论文定位为一项 image-level internal validation study，核心目标是评估扩散增强的内部排序信号、强基线竞争关系和边界条件，而不是提出可直接推广到外部来源或实际使用场景的完整方案。

# Methods

## Study design

本研究为结构约束扩散增强在小样本 GCT X-ray ROI 分类中的 image-level internal validation study。真实图像先固定为 train、validation 和 TEST manifest；所有合成及派生样本均限制在训练集内；validation 和 TEST 始终保持真实图像。TEST 不参与生成图筛选、阈值选择、模型选择、评分规则设计、人工回选或超参数调节。

当前数据可支持 sample_id、image_path 和已记录 parent_id 层面的隔离审计，但没有可靠图像到患者、病例或检查级映射。因此，本文不声称 patient-level、case-level 或 exam-level split。non-GCT 集合被描述为 fixed 91-image non-GCT manifest；由于原始抽样脚本、规则和随机种子未归档，本文不声称其为随机、分层或匹配抽样。本研究也不描述为前瞻性锁定方案，v4-51 筛选不描述为专家盲法评价。

## Dataset and task definition

本文使用公开去标识 BTXRD 骨肿瘤 X-ray 数据[1]。BTXRD 元数据中可识别 93 张 GCT 图像，本研究固定 manifest 使用其中 91 张；IMG000248 和 IMG000249 未进入固定 GCT 队列的原始原因未归档。non-GCT 候选池为 1,774 张非 GCT 骨肿瘤图像，本研究固定使用其中 91 张，包括 benign 73 张、malignant 18 张；来源为 Center 1 65 张、Center 2 12 张、Center 3 14 张。

主任务为 ROI512 GCT-vs-Other 二分类。GCT 为正类，Other 为固定 non-GCT 集合。固定图像级划分为 train 72 GCT + 72 Other、validation 9 GCT + 9 Other 和 TEST 10 GCT + 10 Other。full image、分割、low18/low36、two-stage、filtered25、QScore/DA-QScore、ROI-DiffMix、P2/P3、SimCLR 和外部 v6 pilot 均作为补充、消融或边界分析。

## ROI preprocessing

ROI 由 BTXRD 的 LabelMe rectangle 或 polygon 标注生成[1,24]。对单个标注文件汇总全部形状点坐标并取联合外接矩形；原图执行 EXIF orientation transpose 并转为灰度；以外接矩形中心为裁剪中心，将正方形边长设为 1.8×max(bbox width, bbox height)，并将裁剪范围限制在原图边界内。裁剪结果保持纵横比，经 LANCZOS 插值缩放至最长边不超过 512 像素，并以黑色背景居中填充为 512×512。分类训练时再缩放至 224×224，将灰度图复制为三通道并按 ImageNet 均值和标准差归一化[25]。

BTXRD 原数据集报告由一名具有 10 年经验的骨肿瘤专科医生完成初始分割和边界框标注，并由一名具有 20 年经验的专科医生复核；50 张图像重复标注 Dice 为 0.90±0.07，边界框 IoU 为 0.91±0.06[1]。这些数值属于原数据集标注一致性验证，本研究未重新执行该验证。

## Structure-constrained diffusion augmentation

结构约束扩散增强以训练侧真实 GCT ROI 为父图像。v4 条件图旨在同时表达病灶 ROI、病灶边界/轮廓以及弱全局骨性上下文。归档算法包括：原图以 INTER_AREA、mask 以 INTER_NEAREST 缩放至 512×512；mask 以 >127 二值化并执行 5×5 闭运算；灰度图经 CLAHE（clipLimit=2.0，tileGridSize=8×8）与 5×5 Gaussian blur；根据灰度中位数设置 Canny 阈值下界 0.66×median、上界 1.33×median，必要时回退至 30/90；再结合 3×3 morphology gradient 与 Otsu 二值化边缘；合并边缘经 3×3 开运算；mask 以 5×5 核膨胀定义 ROI 外区域，5×5 gradient 定义轮廓。单通道条件图赋值为 ROI 外 55、ROI 填充 130、ROI 内结构边缘 210、ROI 轮廓 255，并复制为 RGB。

生成模型以 Stable Diffusion 1.5 为基础潜空间扩散模型，通过 ControlNet 注入 v4 条件[13,14]。文本提示模板为“{anatomical site} X-ray image, grayscale radiograph, bone lesion, medical imaging”，解剖词包括 knee、wrist、shoulder、hip、ankle、pelvis、long bone 和 hand。负向提示用于抑制 color、text、watermark、blurry、low quality、distorted 和 non-medical image。v4-B 推理设置使用训练侧 72 个条件，guidance scale 6.0、ControlNet scale 1.0、seed 42、50 steps，共生成 72 张候选图像。所有候选父图像均来自训练集。

## Synthetic sample selection and training sets

v4-B 的 72 张候选经研究者人工筛选，并使用 AI 辅助整理或复核后保留 51 张、排除 21 张，形成 v4-51。筛选用于排除明显伪影、ROI 偏移、条件冲突、骨性上下文异常或标签语义异常；最终纳入与排除决定由研究者作出。由于逐图排除理由和完整筛选锁定记录不充分，v4-51 仅表述为人工筛选子集，不表述为算法自动选择、专家盲法筛选或客观最佳子集。

v4-random25 从有序、人工筛选后的 v4-51 清单中使用 random.Random(42).sample(candidates, 25) 无放回抽取 25 张，并非从原始 72 张 v4-B 候选中直接随机抽取。ControlNet ROI inpainting 使用 36 张训练侧真实 GCT 父图像，每张生成 2 张候选，共 72 张；参数为 30 steps、guidance scale 5.0、ControlNet scale 1.0、strength 0.3。人工筛选并使用 AI 辅助整理或复核后保留 25 张，且每个父图像最多保留 1 张，形成 inpaint-selected25。

主训练集合为：Real 与 StrongAug 均为 72 GCT + 72 Other；Oversample25、ROI-CopyPaste25、v4-random25 和 inpaint-selected25 均为 97 GCT 项 + 72 Other 项；v4-51 为 123 GCT 项 + 72 Other 项。所有方法共用同一真实 validation（9+9）和 TEST（10+10）。

## Classifier training and evaluation

主分类器为 ImageNet 初始化 ResNet18[25,30]。输入为 224×224 三通道 ROI，训练上限 80 epochs，batch size 16，优化器 AdamW[31]，初始学习率 1×10^-4，weight decay 1×10^-4，启用 AMP。损失函数为 BCEWithLogitsLoss，pos_weight = n_negative/n_positive，并使用 weighted sampler。在线增强包括水平翻转 p=0.5、旋转 ±10°、brightness/contrast jitter 0.12。每个 run 按 validation PR-AUC 选择最佳 checkpoint，若 PR-AUC 不可计算则回退 validation F1；脚本包含默认 patience=15 早停逻辑。所有主结果使用随机种子 42、123 和 3407 的均值±标准差。

ROC-AUC 和 PR-AUC 为阈值无关排序指标，Accuracy、F1、Sensitivity、Specificity 和 Precision 为阈值依赖工作点指标[27–29]。主结果使用固定阈值 0.5。P1B 被定义为 validation-only threshold sensitivity analysis：候选阈值包括 0–1 步长 0.001 网格、全部 validation 预测概率和 0.5；首先最大化 validation F1，并列时依次选择更高 Sensitivity、更高 Specificity 和更高阈值。TEST 不参与阈值选择。


## Metric definitions and statistical summaries

The binary classifier produced a logit \(z_i\) for image \(i\), with predicted probability \(p_i=\sigma(z_i)\). For class imbalance handling, the main runs used `BCEWithLogitsLoss` with positive-class weighting:

\[
\mathcal{L} = -\frac{1}{N}\sum_{i=1}^{N}\left[w_{+}y_i\log\sigma(z_i) + (1-y_i)\log(1-\sigma(z_i))\right],
\quad
w_{+}=\frac{n_{\mathrm{negative}}}{n_{\mathrm{positive}}}.
\]

ROC-AUC was interpreted as a threshold-free ranking measure. Conceptually,

\[
\mathrm{AUC}_{\mathrm{ROC}} = P(s_{+} > s_{-}),
\]

where \(s_{+}\) and \(s_{-}\) denote predicted scores for randomly sampled positive and negative images. Precision, Recall/Sensitivity, Specificity and F1 were computed at a selected threshold \(\theta\):

\[
\mathrm{Precision}=\frac{TP}{TP+FP},\quad
\mathrm{Recall/Sensitivity}=\frac{TP}{TP+FN},\quad
\mathrm{Specificity}=\frac{TN}{TN+FP},
\]

\[
\mathrm{F1}=\frac{2\,\mathrm{Precision}\,\mathrm{Recall}}{\mathrm{Precision}+\mathrm{Recall}}.
\]

PR-AUC summarized the precision-recall curve obtained by threshold scanning and was treated as a ranking-oriented metric for the positive class. The primary TEST results used the fixed threshold \(\theta=0.5\). In the validation-calibrated sensitivity analysis, thresholds were selected on validation predictions only:

\[
\theta^*=\arg\max_{\theta} \mathrm{F1}_{\mathrm{val}}(\theta),
\]

with ties resolved by higher validation Sensitivity, then higher Specificity, then higher threshold. TEST predictions were not used for threshold selection.

Across the three random seeds \(s\in\{42,123,3407\}\), each reported metric \(m_s\) was summarized as:

\[
\bar{m}=\frac{1}{3}\sum_{s=1}^{3}m_s,\quad
\mathrm{SD}=\sqrt{\frac{1}{2}\sum_{s=1}^{3}(m_s-\bar{m})^2}.
\]

Because all seeds shared the same fixed image-level split, these summaries describe training-randomness variation only and not split uncertainty.


## Reproducibility and leakage audit

研究流程见 Figure 1。归档审计显示，训练、validation 和 TEST 在 sample_id、image_path 和已记录 parent_id 层面交叉数为 0；validation/TEST 中合成样本数量为 0；合成、inpainting、copy-paste、DiffMix、QScore 和 DA-QScore 派生样本均仅进入训练集；所有合成父样本来自训练侧真实图像。该审计降低了图像级派生样本污染评价集的风险，但无法确认患者、病例或检查级隔离，因为数据中缺少可靠映射。

# Results

## Internal real-image TEST performance at fixed threshold 0.5

Table 1 和 Figure 2 给出主比较在内部真实图 TEST 上的固定阈值 0.5 结果。v4-51 获得数值最高平均 PR-AUC（0.8961±0.0180），并与 inpaint-selected25 并列数值最高平均 ROC-AUC（0.8533±0.0115 与 0.8533±0.0252）。然而，Oversample25 获得数值最高 Accuracy、F1 和 Sensitivity。Figure 3 进一步显示，这一正向信号主要集中在排序指标，而不是固定阈值决策指标。

**Table 1. Internal real-image TEST performance at fixed threshold 0.5. Values are mean±standard deviation across three seeds.**

| Method | ROC-AUC | PR-AUC | Accuracy | F1 | Sensitivity | Specificity | Interpretation |
|---|---:|---:|---:|---:|---:|---:|---|
| Real | 0.8033±0.0929 | 0.8539±0.0655 | 0.7333±0.0764 | 0.6906±0.0957 | 0.6000±0.1000 | 0.8667±0.0577 | Real baseline |
| StrongAug | 0.8267±0.0702 | 0.8790±0.0355 | 0.7667±0.0289 | 0.7393±0.0295 | 0.6667±0.1155 | 0.8667±0.1528 | Strong traditional baseline |
| Oversample25 | 0.8433±0.0416 | 0.8794±0.0354 | 0.7833±0.0289 | 0.7776±0.0407 | 0.7667±0.1155 | 0.8000±0.1000 | Numerically highest fixed-threshold Accuracy/F1/Sensitivity |
| ROI-CopyPaste25 | 0.8367±0.0289 | 0.8540±0.0344 | 0.7500±0.0500 | 0.7466±0.0411 | 0.7333±0.0577 | 0.7667±0.1155 | Strong local real-ROI baseline |
| v4-random25 | 0.8300±0.0557 | 0.8668±0.0447 | 0.7333±0.0289 | 0.6996±0.0646 | 0.6333±0.1155 | 0.8333±0.0577 | Random subset from the human-screened v4-51 pool |
| v4-51 | 0.8533±0.0115 | 0.8961±0.0180 | 0.7500±0.0500 | 0.7353±0.0561 | 0.7000±0.1000 | 0.8000±0.1000 | Numerically highest PR-AUC and tied numerically highest ROC-AUC |
| inpaint-selected25 | 0.8533±0.0252 | 0.8813±0.0152 | 0.7500±0.0000 | 0.7162±0.0179 | 0.6333±0.0577 | 0.8667±0.0577 | Supplementary local diffusion result |

## Validation-calibrated threshold sensitivity analysis

P1B 使用 validation 选择阈值，属于敏感性分析而非主结果。阈值校准后，ROC-AUC 和 PR-AUC 基本保持不变，而 F1、Sensitivity 和 Specificity 发生重排。ROI-CopyPaste25 的 F1 数值最高，v4-51 仍保持排序指标的数值最高均值但未获得数值最高 F1。Real 的平均阈值极低并带来高 Sensitivity 与低 Specificity，提示小 validation 集下工作点选择不稳定。

**Table 2. Validation-calibrated threshold sensitivity analysis.**

| Method | Mean threshold | ROC-AUC | PR-AUC | F1 | Sensitivity | Specificity |
|---|---:|---:|---:|---:|---:|---:|
| Real | 0.0165 | 0.8000 | 0.8529 | 0.7479 | 0.9000 | 0.4667 |
| StrongAug | 0.2808 | 0.8267 | 0.8790 | 0.7420 | 0.7667 | 0.7000 |
| Oversample25 | 0.3685 | 0.8433 | 0.8794 | 0.7300 | 0.8000 | 0.6333 |
| ROI-CopyPaste25 | 0.4425 | 0.8367 | 0.8540 | 0.7536 | 0.7667 | 0.7333 |
| v4-random25 | 0.2596 | 0.8300 | 0.8668 | 0.7343 | 0.8333 | 0.5667 |
| v4-51 | 0.2382 | 0.8533 | 0.8961 | 0.7172 | 0.8000 | 0.5667 |
| inpaint-selected25 | 0.4904 | 0.8533 | 0.8813 | 0.7322 | 0.7333 | 0.7333 |

## Boundary evidence from supplementary and exploratory analyses

为避免探索实验冲淡主线，Table 3 和 Figure 4 汇总各边界分析的主要观察，详细数值见 Appendix。总体上，这些分析支持同一结论：内部 ROI 协议下存在排序信号，但输入范围、分割任务、低样本设置、筛选策略、混合增强、自监督预训练和组合增强均未显示稳定扩展收益。

**Table 3. Boundary evidence summary. Detailed tables are provided in the Appendix.**

| Analysis | Main observation | Interpretation |
|---|---|---|
| Full image vs ROI crop | Full-image ROC-AUC/PR-AUC/F1 整体低于 ROI crop | ROI crop 是当前分类性能的重要前提 |
| Segmentation | Real Dice/IoU 为 0.8659±0.0167/0.7689±0.0256；v4-B 为 0.8651±0.0141/0.7679±0.0214 | 分类排序收益不能外推为分割收益 |
| low18/low36 | low18 中 V4 ROC-AUC 高于 Real 但 F1 更低；low36 中 Real 高于 V4 | 不支持“样本越少扩散增强越有效”的规律 |
| filtered25 and two-stage | filtered25 直接训练 ROC-AUC/PR-AUC/F1 为 0.5833/0.5881/0.5263；two-stage 未改善固定阈值 F1 | 代理筛选和训练日程未稳定转化为收益 |
| DAQ and ROI-DiffMix | DA-QScore-positive25 仅有弱 PR-AUC 信号；ROI-DiffMix 多版本 PR-AUC 均低于主扩散集合 | 下游感知评分和局部残差混合未成为稳定主方法 |
| P2/P3 combination | 组合增强未超过 v4-51 排序指标或 Oversample25 固定阈值优势 | 简单叠加强化了工作点代价 |
| SimCLR | SimCLR 相关设置低于对应直接训练结果[26] | 当前协议下自监督预训练未形成收益证据 |

## Exploratory negative external v6 pilot

外部 v6 pilot 为小型 inference-only 负向外部探索。外部数据共 40 张真实图像（17 GCT、23 non-GCT），按 21 个外部记录单元聚合预测（8 GCT、13 non-GCT），使用内部训练得到的 15 个 checkpoint 和内部 validation 阈值。外部数据不参与训练、模型选择或阈值调节。

**Table 4. Exploratory external v6 pilot inference-only results.**

| Method | Aggregated ROC-AUC | Aggregated PR-AUC |
|---|---:|---:|
| Real | 0.5449 | 0.4371 |
| Oversample25 | 0.5385 | 0.4373 |
| ROI-CopyPaste25 | 0.4904 | 0.4303 |
| v4-51 | 0.5128 | 0.4242 |
| StrongAug | 0.5192 | 0.4195 |

外部 v6 pilot 结果接近随机水平，未复现 v4-51 的内部排序优势。因此，本文结果应被理解为固定图像级内部 ROI 协议下的指标依赖信号，而不是跨来源稳定迁移证据。

# Discussion

## Metric-dependent benefit

主要发现具有指标依赖性：结构约束扩散增强在内部 ROI 协议下改善了排序指标，但未主导固定阈值决策指标。v4-51 在 PR-AUC 上数值最高，并与 inpaint-selected25 并列 ROC-AUC 数值最高；同时，Oversample25 在 Accuracy、F1 和 Sensitivity 上数值最高。该结果提示，合成样本可能改变连续预测分数排序，却不一定改善固定阈值 0.5 附近的正负判定。

这种分化在小样本二分类中尤其重要。ROC-AUC 和 PR-AUC 反映不同阈值下的排序质量，而 F1、Sensitivity 和 Specificity 取决于特定工作点[27–29]。P1B 敏感性分析进一步说明，工作点指标会随 validation 阈值选择发生重排。因而，若只报告 PR-AUC/ROC-AUC，可能高估扩散增强的实际决策表现；若只报告固定阈值 F1，则可能忽略排序层面的补充信号。

## Why strong non-generative baselines matter

Oversample25 的固定阈值优势提醒我们，小样本医学分类并不必然需要复杂生成流程才能改善训练信号。重复真实阳性 ROI 可增加正类暴露频率，且不引入生成域偏移。StrongAug 和 ROI-CopyPaste25 也分别提供可控外观扰动和真实局部病灶信息。将这些方法作为强基线，有助于避免把相对 Real 的提升误读为相对所有非生成式增强的整体优势。

## ROI dependency and task specificity

主结果依赖病灶中心化 ROI crop。full image 结果整体弱于 ROI crop，说明当前固定协议中的主要判别信息更集中于病灶及邻近骨性区域。v4 条件同样围绕 ROI mask、病灶边界和弱骨性上下文构建，因此生成范围与分类关注区域较为一致。该观察不否定 full image 路线在其他数据规模、模型架构或多视角设定中的可能性，但它限定了本文结果的适用范围。

分割实验同样显示任务特异性。当前 v4-B 未在 Dice/IoU 上超过 Real，提示分类排序收益不能直接外推到像素级边界预测。生成图中的轻微边界偏移、纹理不连续或上下文变化，可能对分割重叠指标产生不同影响。

## Synthetic-real gap and screening bias

v4-51 和 inpaint-selected25 均依赖人工筛选及 AI 辅助整理或复核。该流程用于排除明显失败候选，但不等同于医学真实性认证，也不等同于客观可复现筛选算法。现有 QScore、DA-QScore、filtered25 和 ROI-DiffMix 结果说明，视觉质量、域相似性、高置信度、验证梯度效用或局部残差混合等代理目标并不稳定对应真实图 TEST 收益[17,18,21–23]。

因此，synthetic-real gap 仍是本文的核心边界。即使结构约束降低了无约束生成的空间漂移风险，也不能保证合成图像在病灶语义、局部纹理和采集域方面充分贴近真实数据。本文仅能说明在一个固定内部 ROI 协议下，v4-51 与排序指标改善相关；不能据此认定合成图像具备独立医学真实性或可代替真实数据收集。

## External pilot failure and generalization boundary

外部 v6 pilot 结果接近随机水平，应在讨论中正面解释而不是仅作为局限性列出。可能原因包括外部数据来源、ROI 构建、成像条件、病例组成、标签分布和内部训练阈值不匹配。由于该 pilot 规模小且仅为 inference-only，它不能推翻内部 TEST 结果，但明确限制了任何跨来源稳定迁移表述。

该发现对扩散增强研究具有现实意义：内部真实图 TEST 是必要步骤，但仍不足以支持来源独立结论。未来研究若希望扩大适用范围，需要在模型、阈值和筛选规则锁定后，使用更大规模且来源独立的数据进行评价。

## Implications for future diffusion augmentation studies

本研究支持一种更审慎的扩散增强评价框架。第一，合成样本必须限制在训练集内，真实 validation/TEST 应保持无污染。第二，生成增强应与 Oversample、StrongAug、ROI-CopyPaste 等强基线同时比较。第三，排序指标和固定阈值指标应并列报告。第四，负向结果需要保留，因为它们揭示了筛选、组合、局部混合和外部迁移的边界。

# Limitations

本研究存在以下限制。第一，样本规模小，主队列仅包含 91 张 GCT 和 91 张 Other，TEST 为 10+10 张真实图像，结果可能受少数困难图像和固定 manifest 影响。第二，研究仅为 image-level internal validation，缺少患者、病例或检查级映射，不能确认更高层级隔离。第三，fixed 91-image non-GCT manifest 的原始抽样脚本、规则和随机种子不可用，因此不能描述为随机、分层或匹配抽样。第四，v4-51 和 inpaint-selected25 依赖人工筛选及 AI 辅助整理或复核，缺少完整逐图排除日志和不可变锁定记录。第五，本研究未进行多名独立放射科或骨肿瘤影像专家对合成图医学真实性的系统评价。第六，外部 v6 pilot 规模小且结果接近随机，仅提示外部迁移边界。第七，三个随机种子共用同一固定图像级划分，只反映训练随机性，不反映划分不确定性。第八，现有 bootstrap 和 sign-flip 文件属于探索性分析，本稿不作确认性组间推断结论。

# Conclusions

在固定 image-level internal validation 协议下，结构约束扩散增强在 GCT X-ray ROI crop 二分类中显示出指标依赖的补充价值：v4-51 提供数值最高平均 PR-AUC，并与 inpaint-selected25 并列数值最高平均 ROC-AUC；但 Oversample25 仍在固定阈值 Accuracy、F1 和 Sensitivity 上数值最高。full image、分割、低样本、筛选代理、DiffMix、组合增强、自监督预训练和外部 v6 pilot 共同表明，该收益具有明确任务和协议边界。结构约束扩散增强可作为小样本 ROI 分类中探索排序判别能力的补充策略，但仍需来源独立数据、患者或检查级隔离、预设筛选审计和系统医学真实性评价进一步验证。

# Abbreviations

- AI: artificial intelligence
- AMP: automatic mixed precision
- BTXRD: bone tumor X-ray dataset
- DA-QScore: downstream-aware QScore
- DDIM: denoising diffusion implicit models
- DDPM: denoising diffusion probabilistic models
- GCT: giant cell tumor of bone
- PR-AUC: area under the precision-recall curve
- ROC-AUC: area under the receiver operating characteristic curve
- ROI: region of interest
- TEST: held-out internal real-image test set in this manuscript

# Declarations

## Ethics approval and consent to participate

This study used a publicly available de-identified BTXRD dataset. The original ethical approval and consent procedures for the dataset were reported by the dataset providers. The present study was a secondary analysis of publicly available de-identified data and did not involve new participant recruitment or collection of identifiable personal information.

## Consent for publication

Not applicable. This study used publicly available de-identified radiographic images and did not include identifiable personal information.

## Availability of data and materials

The BTXRD dataset analyzed in this study is publicly available at https://doi.org/10.6084/m9.figshare.27865398. Fixed manifests, derived result tables, figure-generation scripts, source-trace files, and analysis scripts generated for this manuscript are available at https://github.com/poan0816/gct-xray-diffusion-augmentation. Original BTXRD radiographic images are not redistributed in the GitHub repository and should be obtained from the original data source. External pilot data are not publicly redistributed because redistribution permission has not been confirmed. Large model checkpoints are not included in the repository unless separately confirmed by the author.

## Competing interests

The author declares that there are no competing interests.

## Funding

This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors.

## Authors' contributions

PY conceived the study, implemented the diffusion augmentation pipeline, performed the downstream experiments, conducted the evidence audit, generated the figures and tables, analyzed the results, and drafted the manuscript. The author read and approved the final manuscript.

## Acknowledgements

The author thanks the BTXRD dataset providers for making the public de-identified bone tumor radiograph dataset available. The author also thanks [SUPERVISOR NAME] for academic guidance and feedback during the study.

## Code availability

The code for preprocessing, experiment configuration, result summarization, evidence tracing, and figure/table generation is available at https://github.com/poan0816/gct-xray-diffusion-augmentation. Large model checkpoints, original radiographic images, and external pilot data are not included in the repository.

## Use of AI tools

During the preparation of this work, OpenAI ChatGPT and OpenAI Codex were used to assist with manuscript structure organization, language editing, code-review assistance, figure/table organization, and evidence-audit documentation. AI tools were also used to assist in organizing and reviewing synthetic-sample screening records. The tools were not used to make autonomous scientific conclusions or autonomous inclusion/exclusion decisions. Final experimental decisions, interpretation of results, manuscript content, and retained/excluded status of synthetic samples were reviewed and determined by the author. No identifiable patient information was intentionally provided to these tools. The author takes full responsibility for the content of the manuscript.

# References

1. Yao S, Huang Y, Wang X, et al. A Radiograph Dataset for the Classification, Localization, and Segmentation of Primary Bone Tumors. Scientific Data. 2025;12:88. DOI: 10.1038/s41597-024-04311-y. Dataset DOI: 10.6084/m9.figshare.27865398.
2. Chakarun CJ, Forrester DM, Gottsegen CJ, Patel DB, White EA, Matcuk GR Jr. Giant Cell Tumor of Bone: Review, Mimics, and New Developments in Treatment. RadioGraphics. 2013;33(1):197–211. DOI: 10.1148/rg.331125089.
3. Murphey MD, Nomikos GC, Flemming DJ, Gannon FH, Temple HT, Kransdorf MJ. Imaging of Giant Cell Tumor and Giant Cell Reparative Granuloma of Bone: Radiologic-Pathologic Correlation. RadioGraphics. 2001;21(5):1283–1309. DOI: 10.1148/radiographics.21.5.g01se251283.
4. Pachetti E, Colantonio S. A systematic review of few-shot learning in medical imaging. Artificial Intelligence in Medicine. 2024;152:102949. DOI: 10.1016/j.artmed.2024.102949.
5. Cheplygina V. Cats or CAT scans: Transfer learning from natural or medical image source data sets? Current Opinion in Biomedical Engineering. 2019;9:21–27. DOI: 10.1016/j.cobme.2018.12.005.
6. Garcea F, Serra A, Lamberti F, Morra L. Data augmentation for medical imaging: A systematic literature review. Computers in Biology and Medicine. 2023;152:106391. DOI: 10.1016/j.compbiomed.2022.106391.
7. Goceri E. Medical image data augmentation: techniques, comparisons and interpretations. Artificial Intelligence Review. 2023;56:12561–12605. DOI: 10.1007/s10462-023-10453-z.
8. Kebaili A, Lapuyade-Lahorgue J, Ruan S. Deep Learning Approaches for Data Augmentation in Medical Imaging: A Review. Journal of Imaging. 2023;9(4):81. DOI: 10.3390/jimaging9040081.
9. Chawla NV, Bowyer KW, Hall LO, Kegelmeyer WP. SMOTE: Synthetic Minority Over-sampling Technique. Journal of Artificial Intelligence Research. 2002;16:321–357. DOI: 10.1613/jair.953.
10. Ghiasi G, Cui Y, Srinivas A, et al. Simple Copy-Paste Is a Strong Data Augmentation Method for Instance Segmentation. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR). 2021:2918–2928. DOI: 10.1109/CVPR46437.2021.00294.
11. Ho J, Jain A, Abbeel P. Denoising Diffusion Probabilistic Models. Advances in Neural Information Processing Systems (NeurIPS). 2020;33:6840–6851. arXiv:2006.11239.
12. Song J, Meng C, Ermon S. Denoising Diffusion Implicit Models. International Conference on Learning Representations (ICLR). 2021. arXiv:2010.02502.
13. Rombach R, Blattmann A, Lorenz D, Esser P, Ommer B. High-Resolution Image Synthesis with Latent Diffusion Models. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR). 2022:10684–10695. DOI: 10.1109/CVPR52688.2022.01042.
14. Zhang L, Rao A, Agrawala M. Adding Conditional Control to Text-to-Image Diffusion Models. Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV). 2023:3836–3847. DOI: 10.1109/ICCV51070.2023.00355.
15. Kazerouni A, Aghdam EK, Heidari M, et al. Diffusion models in medical imaging: A comprehensive survey. Medical Image Analysis. 2023;88:102846. DOI: 10.1016/j.media.2023.102846.
16. Zhang Z, Yao S, Wang X, et al. DiffBoost: Enhancing Medical Image Segmentation via Text-Guided Diffusion Model. IEEE Transactions on Medical Imaging. 2025. DOI: 10.1109/TMI.2024.3519307.
17. Koetzier LR, Wu J, Mastrodicasa D, et al. Generating Synthetic Data for Medical Imaging. Radiology. 2024;312(3):e232471. DOI: 10.1148/radiol.232471.
18. Chen RJ, Lu MY, Chen TY, Williamson DFK, Mahmood F. Synthetic data in machine learning for medicine and healthcare. Nature Biomedical Engineering. 2021;5:493–497. DOI: 10.1038/s41551-021-00751-8.
19. Zhang H, Cisse M, Dauphin YN, Lopez-Paz D. mixup: Beyond Empirical Risk Minimization. International Conference on Learning Representations (ICLR). 2018. OpenReview: r1Ddp1-Rb.
20. Yun S, Han D, Chun S, Oh SJ, Yoo Y, Choe J. CutMix: Regularization Strategy to Train Strong Classifiers With Localizable Features. Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV). 2019:6023–6032. DOI: 10.1109/ICCV.2019.00612.
21. Koh PW, Liang P. Understanding Black-box Predictions via Influence Functions. Proceedings of the 34th International Conference on Machine Learning (ICML), PMLR. 2017;70:1885–1894.
22. Ghorbani A, Zou J. Data Shapley: Equitable Valuation of Data for Machine Learning. Proceedings of the 36th International Conference on Machine Learning (ICML), PMLR. 2019;97:2242–2251.
23. Yoon J, Arik S, Pfister T. Data Valuation using Reinforcement Learning. Proceedings of the 37th International Conference on Machine Learning (ICML), PMLR. 2020;119:10842–10851.
24. Russell BC, Torralba A, Murphy KP, Freeman WT. LabelMe: A Database and Web-Based Tool for Image Annotation. International Journal of Computer Vision. 2008;77:157–173. DOI: 10.1007/s11263-007-0090-8.
25. Deng J, Dong W, Socher R, Li LJ, Li K, Fei-Fei L. ImageNet: A large-scale hierarchical image database. Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR). 2009:248–255. DOI: 10.1109/CVPR.2009.5206848.
26. Chen T, Kornblith S, Norouzi M, Hinton G. A Simple Framework for Contrastive Learning of Visual Representations. Proceedings of the 37th International Conference on Machine Learning (ICML), PMLR. 2020;119:1597–1607.
27. Fawcett T. An introduction to ROC analysis. Pattern Recognition Letters. 2006;27(8):861–874. DOI: 10.1016/j.patrec.2005.10.010.
28. Davis J, Goadrich M. The relationship between Precision-Recall and ROC curves. Proceedings of the 23rd International Conference on Machine Learning (ICML). 2006:233–240. DOI: 10.1145/1143844.1143874.
29. Saito T, Rehmsmeier M. The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets. PLoS ONE. 2015;10(3):e0118432. DOI: 10.1371/journal.pone.0118432.
30. He K, Zhang X, Ren S, Sun J. Deep Residual Learning for Image Recognition. Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR). 2016:770–778. DOI: 10.1109/CVPR.2016.90.
31. Loshchilov I, Hutter F. Decoupled Weight Decay Regularization. International Conference on Learning Representations (ICLR). 2019. OpenReview: Bkg6RiCqY7.

# Supplementary / Appendix

## Appendix A. Supplementary methods: condition version development and exploratory modules

条件版本从 v1 到 v4 逐步演化：v1 使用 R=edge、G=mask contour、B=mask；v2 将 ROI 填充、轮廓和 ROI 内边缘复制为 RGB，训练 2,000 步；v3 在 v2 基础上加入解剖提示，训练 4,000 步；v4 使用 ROI 内强结构与 ROI 外弱骨性上下文，训练 4,000 步。v3/v4 的 A/B 推理设置均使用训练侧 72 个条件，B 组对应 guidance scale 6.0、ControlNet scale 1.0、seed 42、50 steps。

QScore 基于静态质量或域相似性组织候选；DA-QScore 引入真实 validation 上的梯度效用估计；ROI-DiffMix 在 ROI 内混合真实图与合成图残差；SimCLR 改变分类表示预训练方式[26]；filtered25、two-stage、P2 hybrid 和 P3-lite 用于测试筛选、训练日程、组合增强和父样本集中选择。上述模块均为探索性或边界分析，不构成主方法。

## Appendix B. Full image versus ROI crop

| Method | Full-image ROC-AUC | ROI ROC-AUC | Full-image PR-AUC | ROI PR-AUC | Full-image F1 | ROI F1 |
|---|---:|---:|---:|---:|---:|---:|
| Real | 0.6133 | 0.8033 | 0.6614 | 0.8539 | 0.5682 | 0.6906 |
| Oversample25 | 0.4967 | 0.8433 | 0.6338 | 0.8794 | 0.4316 | 0.7776 |
| v4-51 | 0.5400 | 0.8533 | 0.6434 | 0.8961 | 0.3711 | 0.7353 |
| v4-random25 | 0.5967 | 0.8300 | 0.6528 | 0.8668 | 0.5344 | 0.6996 |

## Appendix C. Segmentation results

| Method | Dice | IoU |
|---|---:|---:|
| Real | 0.8659±0.0167 | 0.7689±0.0256 |
| Traditional augmentation | 0.8645±0.0021 | 0.7677±0.0030 |
| v3-B | 0.8625±0.0130 | 0.7642±0.0188 |
| v4-B | 0.8651±0.0141 | 0.7679±0.0214 |
| v4-B + traditional augmentation | 0.8626±0.0075 | 0.7640±0.0124 |

## Appendix D. low18/low36 low-sample analyses

| Setting | Method | ROC-AUC | F1 |
|---|---|---:|---:|
| low18 | Real | 0.7233 | 0.6562 |
| low18 | Oversample | 0.6800 | 0.5264 |
| low18 | V4 | 0.7733 | 0.5335 |
| low36 | Real | 0.8400 | 0.7302 |
| low36 | Oversample | 0.7833 | 0.7027 |
| low36 | V4 | 0.8033 | 0.6405 |

## Appendix E. Exploratory ablation and negative-result table

| Method | ROC-AUC | PR-AUC | F1 | Sensitivity | Specificity | Interpretation |
|---|---:|---:|---:|---:|---:|---|
| Qscore-v1-mixed-top25 | 0.8400±0.0458 | 0.8599±0.0356 | 0.6528±0.0241 | 0.5333±0.0577 | 0.9000±0.1000 | Static scoring did not become a stable selector |
| Qscore-v1-mixed-top51 | 0.8300±0.0361 | 0.8629±0.0217 | 0.6464±0.0980 | 0.5667±0.1528 | 0.8333±0.1155 | Static scoring was not reliable |
| Qscore-v1-v4only-top25 | 0.8200±0.0346 | 0.8379±0.0230 | 0.7228±0.0851 | 0.7000±0.1000 | 0.7667±0.0577 | Better F1 but weak ranking |
| DA-QScore-positive25 | 0.8433±0.0764 | 0.8808±0.0475 | 0.6689±0.0703 | 0.5667±0.0577 | 0.8667±0.1528 | Weak PR-AUC signal only |
| DA-QScore-v2.2-q035-top21 | 0.8067±0.0723 | 0.8493±0.0543 | 0.6784±0.0536 | 0.6000±0.1000 | 0.8333±0.1528 | Extended version did not succeed |
| ROI-DiffMix25 | 0.8200±0.0458 | 0.8541±0.0299 | 0.6792±0.0413 | 0.6333±0.0577 | 0.7667±0.1155 | Early local residual mixing did not succeed |
| ROI-DiffMix25-v3 | 0.7767±0.1002 | 0.8411±0.0681 | 0.7320±0.0816 | 0.6667±0.0577 | 0.8333±0.2082 | F1 acceptable but ranking weak |
| ROI-DiffMix25-v4-strong-real | 0.7800±0.0400 | 0.8380±0.0158 | 0.6419±0.0595 | 0.5667±0.0577 | 0.8000±0.1000 | Strong residual perturbation did not succeed |
| SimCLR-from-scratch→Real | 0.6033±0.0503 | 0.6256±0.0894 | 0.3955±0.2213 | 0.3333±0.2082 | 0.7333±0.1155 | No benefit in current protocol |
| SimCLR-from-scratch→v4-51 | 0.6700±0.0608 | 0.7008±0.0688 | 0.3476±0.2012 | 0.2667±0.2082 | 0.8333±0.1528 | No benefit in current protocol |
| ImageNet-SimCLR→Real | 0.7533±0.0306 | 0.7894±0.0503 | 0.6060±0.0721 | 0.5667±0.1155 | 0.7000±0.1732 | Below corresponding main baseline |
| ImageNet-SimCLR→v4-51 | 0.8333±0.0289 | 0.8650±0.0161 | 0.6661±0.0342 | 0.6333±0.0577 | 0.7333±0.0577 | Below v4-51 direct training |

## Appendix F. P2/P3 and combination augmentation results

| Combination | ROC-AUC | PR-AUC | F1 | Sensitivity | Specificity | Interpretation |
|---|---:|---:|---:|---:|---:|---|
| v4 + oversample | 0.8433 | 0.8803 | 0.7080 | 0.8333 | 0.5000 | Did not exceed v4-51 ranking or Oversample25 threshold advantage |
| v4 + oversample + StrongAug | 0.7533 | 0.8058 | 0.6748 | 0.8000 | 0.4333 | Ranking metrics decreased |
| v4 + oversample + inpaint | 0.7900 | 0.8498 | 0.6825 | 0.9000 | 0.2667 | High Sensitivity but very low Specificity |
| P3-lite-v4-top6-ab12 | 0.8367 | 0.8689 | 0.7146 | 0.9000 | 0.3667 | PR-AUC below v4-51 with positive-biased working point |



