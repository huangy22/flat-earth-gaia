# 地球是平的吗？—— Gaia 知识形式化

本知识包使用 [Gaia Lang](https://github.com/SiliconEinstein/Gaia) 对"地平说"（Flat Earth）阴谋论进行形式化分析，构建因子图并通过置信传播（Belief Propagation）计算后验概率。

## 推理总览

```mermaid
graph TB
    %% 核心结论
    sphere["★ 地球是球体<br/>belief = 1.00"]:::exported
    flat["★ 地球是平面<br/>belief ≈ 0.00"]:::exported

    %% 互斥关系
    sphere ---|"互补 XOR"| flat

    %% === 证据线 1：反驳地平说论据 ===
    subgraph debunk ["反驳地平说六大论据"]
        direction TB
        d1["地平线平直<br/>→ 地球半径太大"]
        d2["水面平坦<br/>→ 引力等势面"]
        d3["看不到曲率<br/>→ 飞行高度不足"]
        d4["南极冰墙<br/>→ 南极条约保护环境"]
        d5["船只消失方式<br/>→ 球面遮挡"]
        d6["太空照片伪造<br/>→ 多国独立验证"]
    end
    debunk -->|"溯因推理<br/>科学解释 ≫ 地平说解释"| all_debunked["所有地平说论据<br/>均已被科学反驳"]
    all_debunked -->|"support p=0.85"| sphere

    %% === 证据线 2：独立正面证据 ===
    subgraph positive ["独立正面证据"]
        direction TB
        p1["埃拉托斯特尼实验<br/>周长 ≈ 40,000 km"]
        p2["南北半球星空<br/>双天极旋转"]
        p3["环球航行/飞行<br/>距离精确吻合"]
        p4["月食圆形阴影<br/>2500年观测记录"]
        p5["时区与极昼极夜<br/>自转球体预测"]
        p6["GPS/北斗导航<br/>椭球体模型运行"]
    end
    positive -->|"归纳推理 + 溯因推理"| sphere

    %% === 证据线 3：阴谋规模论证 ===
    millions["维持阴谋需<br/>数百万人参与"] -->|"support p=0.95"| impossible["大规模阴谋<br/>统计上不可能"]
    impossible -->|"support p=0.90"| sphere

    classDef exported fill:#d4edda,stroke:#28a745,stroke-width:2px,color:#155724
    classDef default fill:#ddeeff,stroke:#4488bb,color:#333
```

## 推理结果

| 命题 | 先验 | 后验 (Belief) | 判定 |
|------|------|--------------|------|
| **地球是球体** | 0.50 (无信息先验) | **1.00** | ✅ 极强支持 |
| **地球是平面** | 0.02 | **0.00** | ❌ 被否定 |

## 三条独立证据线

### 1. 反驳地平说论据（溯因推理）

对地平说的六大常见"证据"逐一进行溯因推理（abduction），比较科学解释与地平说解释的解释力：

| 地平说论据 | 科学解释 | 科学解释力 | 地平说解释力 |
|-----------|---------|-----------|------------|
| 地平线看起来是平的 | 地球半径 6,378 km，5 km 范围内曲率仅 2 m | 0.95 | 0.10 |
| 水面总是平的 | 万有引力等势面 + 贝德福德实验 | 0.95 | 0.10 |
| 飞机上看不到曲率 | 10 km 高度曲率仅 0.2°，高空气球可见 | 0.95 | 0.05 |
| 南极冰墙 | 南极条约保护环境，70 个考察站，10 万+游客/年 | 0.90 | 0.05 |
| 船只从底部消失 | 球面遮挡，望远镜无法恢复已消失部分 | 0.95 | 0.10 |
| 太空照片是 CGI | 6+ 个独立航天国家 + 业余爱好者可验证 | 0.95 | 0.02 |

### 2. 独立正面证据（归纳推理）

| 证据 | 球形地球预测 | 地平说预测 | 实际观测 |
|------|------------|-----------|---------|
| 埃拉托斯特尼实验 | 周长 40,000 km | 两地日影相同 | 周长 40,075 km ✓ |
| 星空旋转 | 南北双天极 | 仅一个旋转中心 | 双天极 ✓ |
| 悉尼→圣地亚哥航班 | 11,300 km / 12.5 h | >30,000 km / >30 h | 11,300 km ✓ |
| 月食阴影 | 始终圆形 | 有时椭圆/线形 | 始终圆形 ✓ |
| 南极极昼 | 23.5° 倾斜预测 | 聚光灯太阳无法照到 | 极昼存在 ✓ |
| GPS/北斗精度 | 米级（椭球体模型） | 无法工作 | 米级 ✓ |

### 3. 阴谋规模论证

维持"球形地球骗局"需要 70+ 国家航天机构、数百万科学家、所有航空公司、所有航海者共同参与——持续 2,500 年。根据 Grimes (2016, PLOS ONE) 的统计模型，>1,000 人的阴谋在 4 年内即会曝光。

## 技术细节

- **知识节点**: 100 (3 settings, 97 claims)
- **推理策略**: 51 (support, abduction, induction, compare)
- **逻辑算子**: 1 (complement)
- **推理方法**: Junction Tree (精确推理)
- **收敛**: 2 次迭代，树宽 = 16ms

## 使用

```bash
cd flat-earth-gaia
uv run gaia compile .
uv run gaia check .
uv run gaia infer .
uv run gaia render . --target docs
```

## 参考

- Eratosthenes of Cyrene, ~240 BCE. 地球周长测量
- Wallace, A.R. (1870). Bedford Level Experiment
- Grimes, D.R. (2016). "On the Viability of Conspiratorial Beliefs." PLOS ONE
- 国际空间站实时视频流: https://www.nasa.gov/nasalive
