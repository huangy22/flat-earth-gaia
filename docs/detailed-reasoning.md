# flat-earth-gaia

Add your description here

## Overview

```mermaid
graph LR
    earth_is_sphere["地球是球体 (1.00)"]:::derived
    earth_is_flat["地球是平面 (0.00)"]:::premise
    earth_is_sphere --> earth_is_sphere

    classDef setting fill:#f0f0f0,stroke:#999,color:#333
    classDef premise fill:#ddeeff,stroke:#4488bb,color:#333
    classDef derived fill:#ddffdd,stroke:#44bb44,color:#333
    classDef question fill:#fff3dd,stroke:#cc9944,color:#333
    classDef background fill:#f5f5f5,stroke:#bbb,stroke-dasharray: 5 5,color:#333
    classDef orphan fill:#fff,stroke:#ccc,stroke-dasharray: 5 5,color:#333
    classDef external fill:#fff,stroke:#aaa,stroke-dasharray: 3 3,color:#333
    classDef weak fill:#fff9c4,stroke:#f9a825,stroke-dasharray: 5 5,color:#333
    classDef contra fill:#ffebee,stroke:#c62828,color:#333
```

## 核心假说：地球是球体还是平面？

<a id="scientific_consensus"></a>

#### 科学共识：地球是椭球体

📋 `scientific_consensus`

> 自公元前3世纪埃拉托斯特尼首次精确测量地球周长以来，科学界已达成共识：地球是一个略扁的椭球体（赤道半径约6,378 km，极半径约6,357 km）。现代大地测量学、卫星观测和太空探索均证实了这一结论。国际大地测量学与地球物理学联合会(IUGG)提供了精确的地球参考椭球体参数（WGS 84）。


<a id="flat_earth_origin"></a>

#### 地平说运动的起源

📋 `flat_earth_origin`

> 现代地平说运动可追溯至19世纪英国作家塞缪尔·罗伯特汉（Samuel Rowbotham），他在1865年出版的《天文学探究》中提出地球是以北极为中心的平坦圆盘。2004年，Daniel Shenton重建了地平说学会（Flat Earth Society），该运动借助社交媒体和YouTube在2010年代后获得了新的关注度。


<a id="earth_is_sphere"></a>

#### 地球是球体 ★

📌 `earth_is_sphere`   |   Belief: **1.00**

> 地球是一个略扁的椭球体，赤道周长约40,075 km，从太空观测呈球形。这一结论得到了天文学、物理学、大地测量学、航天工程等多学科独立证据的支持，且被全球所有国家的航天机构和科学院所认可。

🔗 **support**([大规模阴谋在统计上不可能维持](#conspiracy_impossible))

<details><summary>Reasoning</summary>

如果@conspiracy_impossible 成立——即球形地球阴谋在统计上不可能维持——那么球形地球不是一个阴谋，而是真实的。

</details>


<a id="earth_is_flat"></a>

#### 地球是平面 ★

📌 `earth_is_flat`   |   Prior: 0.02   |   Belief: **0.00**

> 地球是一个以北极为中心的平坦圆盘，南极洲是环绕圆盘边缘的冰墙。太阳和月亮是距地面约5,000 km的小型天体，在平面上方做圆周运动。所有太空照片都是伪造的，全球航天机构和科学界共同参与了欺骗。


<a id="sphere_xor_flat"></a>

#### sphere_xor_flat

📌 `sphere_xor_flat`   |   Belief: **1.00**

> opposite_truth(A, B)


## 地平说的常见论据及其科学反驳。

```mermaid
graph TD
    obs_flat_horizon["观察：地平线看起来是平的 (0.98)"]:::derived
    flat_horizon_science["科学解释：地球半径太大，近距离曲率不可见 (0.98)"]:::premise
    alt_horizon_flat["地平说解释：地平线平直证明地球是平的 (0.95)"]:::premise
    obs_water_level["观察：静止水面看起来是平的 (0.98)"]:::derived
    water_level_science["科学解释：重力使水面呈球面 (0.98)"]:::premise
    alt_water_flat["地平说解释：水面平坦证明地表平坦 (0.95)"]:::premise
    obs_no_visible_curvature["观察：飞机高度看不到明显曲率 (0.97)"]:::derived
    curvature_science["科学解释：曲率在更高海拔处清晰可见 (0.97)"]:::premise
    alt_curvature_hidden["地平说解释：高空照片都是鱼眼镜头/CGI伪造 (0.91)"]:::premise
    obs_antarctica_restricted["观察：南极访问受限 (0.81)"]:::derived
    antarctica_science["科学解释：南极条约保护环境，南极可正常访问 (0.81)"]:::premise
    alt_ice_wall["地平说解释：南极是冰墙，政府合谋隐瞒 (0.74)"]:::premise
    obs_ships_disappear["观察：船只从底部开始消失在地平线 (1.00)"]:::derived
    ships_science["科学解释：球面曲率遮挡船体下部 (1.00)"]:::premise
    alt_ships_perspective["地平说解释：透视效果导致船只'消失' (0.96)"]:::premise
    obs_space_photos["观察：太空照片显示地球是球体 (0.99)"]:::derived
    space_photos_science["科学解释：多国独立航天器确认地球球形 (0.99)"]:::premise
    alt_photos_cgi["地平说解释：所有太空照片都是CGI伪造 (0.83)"]:::premise
    all_claims_debunked["所有地平说论据均已被科学反驳 (0.89)"]:::derived
    strat_0(["support"]):::weak
    flat_horizon_science --> strat_0
    strat_0 --> obs_flat_horizon
    strat_1(["support"]):::weak
    alt_horizon_flat --> strat_1
    strat_1 --> obs_flat_horizon
    strat_4(["support"]):::weak
    water_level_science --> strat_4
    strat_4 --> obs_water_level
    strat_5(["support"]):::weak
    alt_water_flat --> strat_5
    strat_5 --> obs_water_level
    strat_8(["support"]):::weak
    curvature_science --> strat_8
    strat_8 --> obs_no_visible_curvature
    strat_9(["support"]):::weak
    alt_curvature_hidden --> strat_9
    strat_9 --> obs_no_visible_curvature
    strat_12(["support"]):::weak
    antarctica_science --> strat_12
    strat_12 --> obs_antarctica_restricted
    strat_13(["support"]):::weak
    alt_ice_wall --> strat_13
    strat_13 --> obs_antarctica_restricted
    strat_16(["support"]):::weak
    ships_science --> strat_16
    strat_16 --> obs_ships_disappear
    strat_17(["support"]):::weak
    alt_ships_perspective --> strat_17
    strat_17 --> obs_ships_disappear
    strat_20(["support"]):::weak
    space_photos_science --> strat_20
    strat_20 --> obs_space_photos
    strat_21(["support"]):::weak
    alt_photos_cgi --> strat_21
    strat_21 --> obs_space_photos
    strat_24(["support"]):::weak
    flat_horizon_science --> strat_24
    water_level_science --> strat_24
    curvature_science --> strat_24
    antarctica_science --> strat_24
    ships_science --> strat_24
    space_photos_science --> strat_24
    strat_24 --> all_claims_debunked

    classDef setting fill:#f0f0f0,stroke:#999,color:#333
    classDef premise fill:#ddeeff,stroke:#4488bb,color:#333
    classDef derived fill:#ddffdd,stroke:#44bb44,color:#333
    classDef question fill:#fff3dd,stroke:#cc9944,color:#333
    classDef background fill:#f5f5f5,stroke:#bbb,stroke-dasharray: 5 5,color:#333
    classDef orphan fill:#fff,stroke:#ccc,stroke-dasharray: 5 5,color:#333
    classDef external fill:#fff,stroke:#aaa,stroke-dasharray: 3 3,color:#333
    classDef weak fill:#fff9c4,stroke:#f9a825,stroke-dasharray: 5 5,color:#333
    classDef contra fill:#ffebee,stroke:#c62828,color:#333
```

<a id="obs_flat_horizon"></a>

#### 观察：地平线看起来是平的

📌 `obs_flat_horizon`   |   Prior: 0.95   |   Belief: **0.98**

> 站在海边或平原上观察，地平线看起来是一条完美的直线，没有明显的弯曲，无论观察者朝哪个方向看都是如此。

🔗 **support**([地平说解释：地平线平直证明地球是平的](#alt_horizon_flat))

<details><summary>Reasoning</summary>

地平说认为平直地平线直接证明地球是平的

</details>


<a id="flat_horizon_science"></a>

#### 科学解释：地球半径太大，近距离曲率不可见

📌 `flat_horizon_science`   |   Prior: 0.95   |   Belief: **0.98**

> 地球赤道半径约6,378 km，站在海拔2 m处的观察者视野范围约5 km。在5 km的弧长上，地球曲率导致的偏差仅约2 m（约0.04%），远低于人眼的分辨能力。即使在10 km高空的飞机上，地平线的曲率也仅约0.2°，需要大视场角才能察觉。当观测高度超过约20 km时（如高空气球），曲率在照片中清晰可见。


<a id="alt_horizon_flat"></a>

#### 地平说解释：地平线平直证明地球是平的

📌 `alt_horizon_flat`   |   Prior: 0.05   |   Belief: **0.95**

> 地平线看起来是平的，因为地球本身就是平的——如果地球是球体，我们应该能看到弯曲的地平线。


<a id="obs_water_level"></a>

#### 观察：静止水面看起来是平的

📌 `obs_water_level`   |   Prior: 0.95   |   Belief: **0.98**

> 日常观察中，湖泊、水池等静止水面看起来是完全平坦的，水总是找到自己的水平面（water finds its level）。

🔗 **support**([地平说解释：水面平坦证明地表平坦](#alt_water_flat))

<details><summary>Reasoning</summary>

地平说认为水面平坦直接证明地表平坦

</details>


<a id="water_level_science"></a>

#### 科学解释：重力使水面呈球面

📌 `water_level_science`   |   Prior: 0.95   |   Belief: **0.98**

> 根据万有引力定律，地球表面的重力指向地心方向。静止水体的表面与等势面（等重力位面）一致，在球形地球上等势面是球面。大尺度水体确实是弯曲的：大地测量学精确测量显示，贝德福德水平实验（Bedford Level Experiment）在9.7 km距离上水面曲率约7.4 m——Alfred Russel Wallace在1870年的实验中精确测量到了这一曲率偏差，驳斥了Rowbotham的地平说主张。


<a id="alt_water_flat"></a>

#### 地平说解释：水面平坦证明地表平坦

📌 `alt_water_flat`   |   Prior: 0.05   |   Belief: **0.95**

> 水面总是平的证明地球是平的——如果地球是球体，水不可能'粘'在球面上，应该流到最低点聚集。


<a id="obs_no_visible_curvature"></a>

#### 观察：飞机高度看不到明显曲率

📌 `obs_no_visible_curvature`   |   Prior: 0.95   |   Belief: **0.97**

> 从商业飞机巡航高度（约10-12 km）向窗外看，地平线仍然看起来基本平直，感觉不到地球在弯曲。

🔗 **support**([地平说解释：高空照片都是鱼眼镜头/CGI伪造](#alt_curvature_hidden))

<details><summary>Reasoning</summary>

地平说认为所有高空曲率证据都是伪造的

</details>


<a id="curvature_science"></a>

#### 科学解释：曲率在更高海拔处清晰可见

📌 `curvature_science`   |   Prior: 0.95   |   Belief: **0.97**

> 在10-12 km高度，地平线到观察者的视角偏差约3.2°，曲率弯曲约0.2°，通过飞机的小窗口（视场角约30-40°）几乎无法察觉。然而高空气球在30-40 km高度拍摄的照片和视频中，曲率清晰可见。2012年Felix Baumgartner从39 km高空跳伞时的摄像机清晰记录了弯曲的地平线。国际空间站（ISS，高度约408 km）的实时视频流则展示了完整的球形地球。


<a id="alt_curvature_hidden"></a>

#### 地平说解释：高空照片都是鱼眼镜头/CGI伪造

📌 `alt_curvature_hidden`   |   Prior: 0.03   |   Belief: **0.91**

> 所有声称展示地球曲率的高空照片和视频都使用了鱼眼镜头制造弯曲效果，或者直接是CGI合成的虚假图像。


<a id="obs_antarctica_restricted"></a>

#### 观察：南极访问受限

📌 `obs_antarctica_restricted`   |   Prior: 0.80   |   Belief: **0.81**

> 普通人很难前往南极洲内陆，各国政府通过《南极条约》限制了对南极的访问。地平说认为这是为了阻止人们发现'冰墙'真相。

🔗 **support**([地平说解释：南极是冰墙，政府合谋隐瞒](#alt_ice_wall))

<details><summary>Reasoning</summary>

地平说认为南极条约是掩盖冰墙的阴谋

</details>


<a id="antarctica_science"></a>

#### 科学解释：南极条约保护环境，南极可正常访问

📌 `antarctica_science`   |   Prior: 0.95   |   Belief: **0.81**

> 《南极条约》（1959年签署，1961年生效）的目的是保护南极环境和促进科学研究合作，而非隐藏地球形状。截至2024年，30个国家在南极洲运营约70个科学考察站，每年约有5,000名科研人员在南极工作。此外，每年约有超过100,000名游客通过商业旅游公司访问南极半岛。多人已完成南极洲的横穿和环绕——包括2018-19年Colin O'Brady的无辅助独自横穿南极洲（1,500 km），以及多次环南极航行。南极洲面积约1,420万平方公里，是一个真实的大陆，而非无限延伸的冰墙。


<a id="alt_ice_wall"></a>

#### 地平说解释：南极是冰墙，政府合谋隐瞒

📌 `alt_ice_wall`   |   Prior: 0.02   |   Belief: **0.74**

> 南极洲不是一个大陆，而是环绕平面地球边缘的冰墙。各国政府合谋通过《南极条约》阻止人们发现真相。所有声称横穿南极或到达过南极点的人都在撒谎。


<a id="obs_ships_disappear"></a>

#### 观察：船只从底部开始消失在地平线

📌 `obs_ships_disappear`   |   Prior: 0.99   |   Belief: **1.00**

> 从海岸观察远去的船只，船体从底部开始逐渐消失在地平线以下，最后只能看到桅杆顶部，直至完全消失。这一现象自古希腊时代就被亚里士多德记录。

🔗 **support**([地平说解释：透视效果导致船只'消失'](#alt_ships_perspective))

<details><summary>Reasoning</summary>

地平说认为船只消失只是透视效果

</details>


<a id="ships_science"></a>

#### 科学解释：球面曲率遮挡船体下部

📌 `ships_science`   |   Prior: 0.95   |   Belief: **1.00**

> 船只从底部消失是地球曲率的直接证据。在球面上，远处物体的下部会被曲率遮挡。以海拔2 m的观察者为例，距离约5 km处地球表面下降约2 m，恰好足以遮挡船体。使用望远镜可以延长观察距离但不能使已消失的船体重新出现——因为它们确实被地球曲面遮挡了。


<a id="alt_ships_perspective"></a>

#### 地平说解释：透视效果导致船只'消失'

📌 `alt_ships_perspective`   |   Prior: 0.05   |   Belief: **0.96**

> 船只消失只是因为透视效果和人眼分辨率有限——用足够强的望远镜或长焦镜头总能把'消失'的船只重新看到。


<a id="obs_space_photos"></a>

#### 观察：太空照片显示地球是球体

📌 `obs_space_photos`   |   Prior: 0.99   |   Belief: **0.99**

> NASA和其他航天机构发布了大量从太空拍摄的地球照片，包括1972年阿波罗17号拍摄的著名'蓝色弹珠'照片，均显示地球是一个球体。

🔗 **support**([地平说解释：所有太空照片都是CGI伪造](#alt_photos_cgi))

<details><summary>Reasoning</summary>

地平说认为所有太空照片都是CGI造假

</details>


<a id="space_photos_science"></a>

#### 科学解释：多国独立航天器确认地球球形

📌 `space_photos_science`   |   Prior: 0.98   |   Belief: **0.99**

> 地球的球形照片来自多个独立来源：NASA（美国）、ESA（欧洲）、JAXA（日本）、CNSA（中国）、ISRO（印度）、Roscosmos（俄罗斯）等机构的卫星和载人航天任务，以及SpaceX等私营公司的任务。中国的风云系列气象卫星、嫦娥探月工程的返回途中照片，以及国际空间站的24/7实时视频流，都独立确认了地球的球形。任何业余无线电爱好者都可以接收气象卫星的下行链路信号并自行合成地球图像。


<a id="alt_photos_cgi"></a>

#### 地平说解释：所有太空照片都是CGI伪造

📌 `alt_photos_cgi`   |   Prior: 0.01   |   Belief: **0.83**

> 所有太空照片都是NASA用CGI合成的，其他国家的航天机构也参与了这一全球性欺骗。国际空间站的'实时视频'也是在绿幕前拍摄的特效。


<a id="all_claims_debunked"></a>

#### 所有地平说论据均已被科学反驳

📌 `all_claims_debunked`   |   Belief: **0.89**

> 地平说的六大常见论据——地平线平直、水面平坦、看不到曲率、南极冰墙、船只消失方式、太空照片是伪造——全部有完整的科学解释，且这些解释与球形地球模型完全一致。没有任何一条地平说论据需要地球是平的来解释。

🔗 **support**([科学解释：地球半径太大，近距离曲率不可见](#flat_horizon_science), [科学解释：重力使水面呈球面](#water_level_science), [科学解释：曲率在更高海拔处清晰可见](#curvature_science), [科学解释：南极条约保护环境，南极可正常访问](#antarctica_science), [科学解释：球面曲率遮挡船体下部](#ships_science), [科学解释：多国独立航天器确认地球球形](#space_photos_science))

<details><summary>Reasoning</summary>

六条地平说论据分别被独立的科学解释所驳斥：@flat_horizon_science（几何计算）、@water_level_science（万有引力）、@curvature_science（高度与曲率关系）、@antarctica_science（南极条约与考察站数据）、@ships_science（球面遮挡）、@space_photos_science（多国独立卫星照片）。

</details>


## 支持地球是球体的独立证据。

```mermaid
graph TD
    earth_is_sphere["地球是球体 (1.00)"]:::external
    eratosthenes_background["埃拉托斯特尼实验背景"]:::setting
    obs_eratosthenes["埃拉托斯特尼实测地球周长约40,000 km (1.00)"]:::derived
    eratosthenes_confirms_sphere["埃拉托斯特尼实验支持球形地球 (1.00)"]:::premise
    alt_eratosthenes["地平说解释：近距离太阳导致角度差 (0.96)"]:::premise
    obs_stars_north["北半球观测：北极星仰角等于纬度 (1.00)"]:::derived
    obs_stars_south["南半球观测：独立的南天极旋转中心 (1.00)"]:::derived
    obs_circumnavigation_sea["海上环球航行：500年实践 (1.00)"]:::derived
    obs_circumnavigation_air["南半球航线时间与球形模型一致 (1.00)"]:::derived
    obs_circumnavigation_south["南极洲环绕航行距离与球形模型一致 (1.00)"]:::derived
    obs_lunar_eclipse["月食中地球阴影始终是圆形 (0.99)"]:::derived
    lunar_eclipse_science["科学解释：只有球体始终投射圆形阴影 (0.99)"]:::premise
    alt_eclipse["地平说解释：不可见天体遮挡月球 (0.83)"]:::premise
    obs_timezones["全球时区与昼夜分布 (1.00)"]:::derived
    obs_24h_sun["两极的极昼极夜现象 (1.00)"]:::derived
    obs_gps["GPS/北斗等卫星导航系统基于球形模型运行 (0.99)"]:::derived
    gps_science["科学解释：卫星导航精度验证了椭球体模型 (0.99)"]:::premise
    alt_gps_towers["地平说解释：GPS由地面基站而非卫星提供 (0.91)"]:::premise
    obs_millions_involved["维持地平说阴谋需要数百万人参与 (0.99)"]:::premise
    conspiracy_impossible["大规模阴谋在统计上不可能维持 (0.98)"]:::derived
    strat_26(["support"]):::weak
    eratosthenes_confirms_sphere --> strat_26
    strat_26 --> obs_eratosthenes
    strat_27(["support"]):::weak
    alt_eratosthenes --> strat_27
    strat_27 --> obs_eratosthenes
    strat_30(["support"]):::weak
    earth_is_sphere --> strat_30
    strat_30 --> obs_stars_north
    strat_31(["support"]):::weak
    earth_is_sphere --> strat_31
    strat_31 --> obs_stars_south
    strat_32(["induction"]):::weak
    obs_stars_north --> strat_32
    obs_stars_south --> strat_32
    strat_32 --> earth_is_sphere
    strat_33(["support"]):::weak
    earth_is_sphere --> strat_33
    strat_33 --> obs_circumnavigation_sea
    strat_34(["support"]):::weak
    earth_is_sphere --> strat_34
    strat_34 --> obs_circumnavigation_air
    strat_35(["induction"]):::weak
    obs_circumnavigation_sea --> strat_35
    obs_circumnavigation_air --> strat_35
    strat_35 --> earth_is_sphere
    strat_36(["support"]):::weak
    earth_is_sphere --> strat_36
    strat_36 --> obs_circumnavigation_south
    strat_37(["induction"]):::weak
    obs_circumnavigation_sea --> strat_37
    obs_circumnavigation_air --> strat_37
    obs_circumnavigation_south --> strat_37
    strat_37 --> earth_is_sphere
    strat_38(["support"]):::weak
    lunar_eclipse_science --> strat_38
    strat_38 --> obs_lunar_eclipse
    strat_39(["support"]):::weak
    alt_eclipse --> strat_39
    strat_39 --> obs_lunar_eclipse
    strat_42(["support"]):::weak
    earth_is_sphere --> strat_42
    strat_42 --> obs_timezones
    strat_43(["support"]):::weak
    earth_is_sphere --> strat_43
    strat_43 --> obs_24h_sun
    strat_44(["induction"]):::weak
    obs_timezones --> strat_44
    obs_24h_sun --> strat_44
    strat_44 --> earth_is_sphere
    strat_45(["support"]):::weak
    gps_science --> strat_45
    strat_45 --> obs_gps
    strat_46(["support"]):::weak
    alt_gps_towers --> strat_46
    strat_46 --> obs_gps
    strat_49(["support"]):::weak
    obs_millions_involved --> strat_49
    strat_49 --> conspiracy_impossible
    strat_50(["support"]):::weak
    conspiracy_impossible --> strat_50
    strat_50 --> earth_is_sphere
    oper_0{{"⊕"}}
    earth_is_sphere --- oper_0

    classDef setting fill:#f0f0f0,stroke:#999,color:#333
    classDef premise fill:#ddeeff,stroke:#4488bb,color:#333
    classDef derived fill:#ddffdd,stroke:#44bb44,color:#333
    classDef question fill:#fff3dd,stroke:#cc9944,color:#333
    classDef background fill:#f5f5f5,stroke:#bbb,stroke-dasharray: 5 5,color:#333
    classDef orphan fill:#fff,stroke:#ccc,stroke-dasharray: 5 5,color:#333
    classDef external fill:#fff,stroke:#aaa,stroke-dasharray: 3 3,color:#333
    classDef weak fill:#fff9c4,stroke:#f9a825,stroke-dasharray: 5 5,color:#333
    classDef contra fill:#ffebee,stroke:#c62828,color:#333
```

<a id="eratosthenes_background"></a>

#### 埃拉托斯特尼实验背景

📋 `eratosthenes_background`

> 公元前240年左右，古希腊学者埃拉托斯特尼（Eratosthenes of Cyrene）担任亚历山大图书馆馆长期间，听说在夏至日正午时分，塞恩（今埃及阿斯旺）的深井中能看到太阳的倒影（即太阳直射），而同一时刻在亚历山大城阳光与垂直方向有约7.2°的夹角。


<a id="obs_eratosthenes"></a>

#### 埃拉托斯特尼实测地球周长约40,000 km

📌 `obs_eratosthenes`   |   Prior: 0.99   |   Belief: **1.00**

> 埃拉托斯特尼通过测量夏至正午两地的日影角度差（约7.2°，即圆周的1/50），乘以两地距离（约800 km），计算出地球周长约40,000 km。这一结果与现代测量值（40,075 km）的误差不到1%。该方法的前提假设是：(1)太阳足够远使光线平行，(2)地球是球形的。如果地球是平面，两地在同一时刻的日影角度应该相同。

🔗 **support**([地平说解释：近距离太阳导致角度差](#alt_eratosthenes))

<details><summary>Reasoning</summary>

近距离太阳模型可以解释角度差但有其他矛盾

</details>


<a id="eratosthenes_confirms_sphere"></a>

#### 埃拉托斯特尼实验支持球形地球

📌 `eratosthenes_confirms_sphere`   |   Prior: 0.95   |   Belief: **1.00**

> 埃拉托斯特尼的日影角度差实验结果（40,000 km周长）与球形地球模型的预测精确吻合（现代值40,075 km，误差<1%），而地平说模型预测两地日影角度相同，与实验结果矛盾。


<a id="alt_eratosthenes"></a>

#### 地平说解释：近距离太阳导致角度差

📌 `alt_eratosthenes`   |   Prior: 0.05   |   Belief: **0.96**

> 埃拉托斯特尼的实验可以用'太阳距地面很近（约5,000 km）'来解释——近距离太阳在不同地点产生不同角度的光线，不需要地球弯曲。


<a id="obs_stars_north"></a>

#### 北半球观测：北极星仰角等于纬度

📌 `obs_stars_north`   |   Prior: 0.99   |   Belief: **1.00**

> 在北半球观察，所有恒星围绕北极星（Polaris）做圆周运动，北极星的仰角等于观察者的纬度——例如在北纬45°看北极星仰角恰好是45°，在赤道看北极星在地平线上（仰角0°），在南半球则完全看不到北极星。

🔗 **support**([地球是球体](#earth_is_sphere))

<details><summary>Reasoning</summary>

球形地球自转轴指向北极星，仰角随纬度变化是球面几何的直接推论

</details>


<a id="obs_stars_south"></a>

#### 南半球观测：独立的南天极旋转中心

📌 `obs_stars_south`   |   Prior: 0.99   |   Belief: **1.00**

> 在南半球，恒星围绕南天极做圆周运动。南半球的观察者可以看到北半球看不到的星座（如南十字座），反之亦然。两个相距足够远的南半球观察者（如澳大利亚和南非）在同一时刻看到的南天极方向相同，这只有在球面上才成立。

🔗 **support**([地球是球体](#earth_is_sphere))

<details><summary>Reasoning</summary>

球形地球在南半球产生独立的南天极旋转中心

</details>


<a id="obs_circumnavigation_sea"></a>

#### 海上环球航行：500年实践

📌 `obs_circumnavigation_sea`   |   Prior: 0.99   |   Belief: **1.00**

> 1519-1522年，费迪南德·麦哲伦的船队完成了人类首次环球航行。此后500年间，无数次环球航行和环球飞行成功完成。所有环球旅行的距离与球形地球模型预测的距离一致（约40,000 km），而地平说模型（以北极为中心的平面投影）预测的南半球距离会远大于实际。

🔗 **support**([地球是球体](#earth_is_sphere))

<details><summary>Reasoning</summary>

球形地球模型预测环球距离约40,000 km，与500年航海实践一致

</details>


<a id="obs_circumnavigation_air"></a>

#### 南半球航线时间与球形模型一致

📌 `obs_circumnavigation_air`   |   Prior: 0.99   |   Belief: **1.00**

> 商业航线在南半球的飞行时间与球形地球模型的预测完全吻合。例如从澳大利亚悉尼飞往南美洲圣地亚哥的直飞航班约12.5小时，飞行距离约11,300 km，这与球形地球上的大圆航线距离一致。在地平说的平面投影地图上，这一航线需要横跨整个'平面'，距离将超过30,000 km，飞行时间应该超过30小时——与事实严重矛盾。

🔗 **support**([地球是球体](#earth_is_sphere))

<details><summary>Reasoning</summary>

球形地球预测悉尼-圣地亚哥约11,300 km，与航班数据吻合

</details>


<a id="obs_circumnavigation_south"></a>

#### 南极洲环绕航行距离与球形模型一致

📌 `obs_circumnavigation_south`   |   Prior: 0.97   |   Belief: **1.00**

> 南极洲已被多次环绕航行。最新的一次是2022-23赛季，一艘帆船完成了南极洲的完整环绕，总航程约24,000 km，耗时约3个月。这个距离与球形地球上南纬60°附近的周长一致。如果地球是平面（南极是边缘冰墙），环绕'冰墙'的距离将超过130,000 km。

🔗 **support**([地球是球体](#earth_is_sphere))

<details><summary>Reasoning</summary>

球形地球预测南纬60°环绕约24,000 km，与实际航程吻合

</details>


<a id="obs_lunar_eclipse"></a>

#### 月食中地球阴影始终是圆形

📌 `obs_lunar_eclipse`   |   Prior: 0.99   |   Belief: **0.99**

> 在月食期间，地球投射在月球上的阴影始终是圆形的，无论月食发生时地球的朝向如何。自人类有记录以来，已观测到数千次月食，地球阴影从未呈现出非圆形形状。亚里士多德在公元前350年就以此作为地球是球体的论据。

🔗 **support**([地平说解释：不可见天体遮挡月球](#alt_eclipse))

<details><summary>Reasoning</summary>

假设不可见天体造成月食

</details>


<a id="lunar_eclipse_science"></a>

#### 科学解释：只有球体始终投射圆形阴影

📌 `lunar_eclipse_science`   |   Prior: 0.97   |   Belief: **0.99**

> 只有球体在任何方向上投射的阴影都是圆形的。圆盘（平面地球）只有在光源正对盘面时投射圆形阴影；侧面照射时，阴影将是椭圆或线形。由于月食发生在地球不同朝向（不同季节、不同时间），如果地球是平面，至少某些月食中应该出现椭圆或线形阴影。然而历史记录中从未观察到非圆形的地球阴影。


<a id="alt_eclipse"></a>

#### 地平说解释：不可见天体遮挡月球

📌 `alt_eclipse`   |   Prior: 0.01   |   Belief: **0.83**

> 月食不是由地球阴影引起的，而是由一个不可见的'反月'天体遮挡月球造成的。


<a id="obs_timezones"></a>

#### 全球时区与昼夜分布

📌 `obs_timezones`   |   Prior: 0.99   |   Belief: **1.00**

> 地球上不同经度的地区处于不同的时区。当北京是中午12点时，纽约是凌晨0点（冬令时），伦敦是凌晨4点。在任意时刻，地球上大约一半地区处于白天，另一半处于黑夜。昼夜分界线是一条大致呈南北方向的曲线。

🔗 **support**([地球是球体](#earth_is_sphere))

<details><summary>Reasoning</summary>

球形地球自转导致不同经度依次面向太阳，产生时区差异

</details>


<a id="obs_24h_sun"></a>

#### 两极的极昼极夜现象

📌 `obs_24h_sun`   |   Prior: 0.99   |   Belief: **1.00**

> 在北极圈以北，夏季会出现极昼（连续24小时白天），冬季出现极夜。同样，在南极圈以南也出现相反季节的极昼和极夜。在南极洲科考站（如阿蒙森-斯科特南极站）的驻站人员和游客可以亲眼目睹夏季太阳24小时不落的现象。极昼/极夜现象精确符合球形地球自转轴倾斜23.5°的预测。

🔗 **support**([地球是球体](#earth_is_sphere))

<details><summary>Reasoning</summary>

球形地球自转轴23.5°倾斜精确预测了极昼极夜现象

</details>


<a id="obs_gps"></a>

#### GPS/北斗等卫星导航系统基于球形模型运行

📌 `obs_gps`   |   Prior: 0.99   |   Belief: **0.99**

> 全球导航卫星系统（GPS/GLONASS/北斗/Galileo）使用24-30颗在轨卫星为全球任意位置提供米级精度的定位服务。这些系统的轨道计算完全基于球形（椭球体）地球模型和开普勒轨道力学。数十亿人每天使用这些系统，精度持续可靠。中国的北斗导航系统（BDS-3）使用35颗卫星，在亚太地区提供厘米级精度的定位增强服务。

🔗 **support**([地平说解释：GPS由地面基站而非卫星提供](#alt_gps_towers))

<details><summary>Reasoning</summary>

地平说认为GPS靠地面基站而非卫星

</details>


<a id="gps_science"></a>

#### 科学解释：卫星导航精度验证了椭球体模型

📌 `gps_science`   |   Prior: 0.97   |   Belief: **0.99**

> 卫星导航系统的工作原理依赖于卫星在已知轨道上的精确位置和信号传播时间。轨道计算使用椭球体地球模型（WGS 84参考椭球），信号传播时间需要根据广义相对论进行修正（卫星钟因引力势差和相对速度效应每天偏差约38微秒）。如果地球模型错误，定位误差将达到数百甚至数千公里——而实际系统稳定提供米级精度，证明椭球体模型是正确的。4个独立的卫星导航系统（美国GPS、俄罗斯GLONASS、中国北斗、欧洲Galileo）使用相同的地球模型并互操作。


<a id="alt_gps_towers"></a>

#### 地平说解释：GPS由地面基站而非卫星提供

📌 `alt_gps_towers`   |   Prior: 0.02   |   Belief: **0.91**

> GPS定位实际上是通过地面基站实现的，而非太空中的卫星。所有'卫星'都是虚构的。


<a id="obs_millions_involved"></a>

#### 维持地平说阴谋需要数百万人参与

📌 `obs_millions_involved`   |   Prior: 0.99   |   Belief: **0.99**

> 如果地球是平的，维持'球形地球'骗局需要以下机构和人员全部参与阴谋：NASA（约18,000名员工）、ESA、JAXA、Roscosmos、CNSA、ISRO等70+国家的航天机构；全球数万名天文学家、物理学家、测量学家；所有航空公司的飞行员和空管人员；所有远洋航海者；所有通信卫星运营商；以及历史上从毕达哥拉斯到爱因斯坦2,500年间的无数科学家。保守估计涉及数百万人。


<a id="conspiracy_impossible"></a>

#### 大规模阴谋在统计上不可能维持

📌 `conspiracy_impossible`   |   Belief: **0.98**

> 涉及数百万人的全球性阴谋在统计上是不可能的。根据David Robert Grimes 2016年发表在PLOS ONE上的阴谋持续性数学模型，超过约1,000人参与的阴谋在4年内就会被曝光。一个涉及数百万人、持续数百年的阴谋的维持概率趋近于零。在整个地平说运动历史中，从未有任何可靠的'内部人士'揭露球形地球是骗局。

🔗 **support**([维持地平说阴谋需要数百万人参与](#obs_millions_involved))

<details><summary>Reasoning</summary>

根据@obs_millions_involved 的规模分析和Grimes的统计模型，维持一个涉及数百万人、横跨70+国家、持续2,500年的阴谋在数学上的概率趋近于零。

</details>


## Inference Results

**BP converged:** True (2 iterations)

| Label | Type | Prior | Belief | Role |
|-------|------|-------|--------|------|
| [earth_is_flat](#earth_is_flat) | claim | 0.02 | 0.0000 | independent |
| [alt_ice_wall](#alt_ice_wall) | claim | 0.02 | 0.7382 | independent |
| [obs_antarctica_restricted](#obs_antarctica_restricted) | claim | 0.80 | 0.8072 | derived |
| [antarctica_science](#antarctica_science) | claim | 0.95 | 0.8076 | independent |
| [alt_eclipse](#alt_eclipse) | claim | 0.01 | 0.8265 | independent |
| [alt_photos_cgi](#alt_photos_cgi) | claim | 0.01 | 0.8313 | independent |
| [all_claims_debunked](#all_claims_debunked) | claim | — | 0.8895 | derived |
| [alt_gps_towers](#alt_gps_towers) | claim | 0.02 | 0.9067 | independent |
| [alt_curvature_hidden](#alt_curvature_hidden) | claim | 0.03 | 0.9104 | independent |
| [alt_horizon_flat](#alt_horizon_flat) | claim | 0.05 | 0.9477 | independent |
| [alt_water_flat](#alt_water_flat) | claim | 0.05 | 0.9477 | independent |
| [alt_eratosthenes](#alt_eratosthenes) | claim | 0.05 | 0.9622 | independent |
| [alt_ships_perspective](#alt_ships_perspective) | claim | 0.05 | 0.9629 | independent |
| [obs_no_visible_curvature](#obs_no_visible_curvature) | claim | 0.95 | 0.9666 | derived |
| [curvature_science](#curvature_science) | claim | 0.95 | 0.9666 | independent |
| [obs_flat_horizon](#obs_flat_horizon) | claim | 0.95 | 0.9804 | derived |
| [obs_water_level](#obs_water_level) | claim | 0.95 | 0.9804 | derived |
| [flat_horizon_science](#flat_horizon_science) | claim | 0.95 | 0.9804 | independent |
| [water_level_science](#water_level_science) | claim | 0.95 | 0.9804 | independent |
| [conspiracy_impossible](#conspiracy_impossible) | claim | — | 0.9836 | derived |
| [obs_lunar_eclipse](#obs_lunar_eclipse) | claim | 0.99 | 0.9871 | derived |
| [lunar_eclipse_science](#lunar_eclipse_science) | claim | 0.97 | 0.9871 | independent |
| [obs_millions_involved](#obs_millions_involved) | claim | 0.99 | 0.9923 | independent |
| [obs_space_photos](#obs_space_photos) | claim | 0.99 | 0.9928 | derived |
| [space_photos_science](#space_photos_science) | claim | 0.98 | 0.9928 | independent |
| [gps_science](#gps_science) | claim | 0.97 | 0.9931 | independent |
| [obs_gps](#obs_gps) | claim | 0.99 | 0.9931 | derived |
| [eratosthenes_confirms_sphere](#eratosthenes_confirms_sphere) | claim | 0.95 | 0.9954 | independent |
| [obs_eratosthenes](#obs_eratosthenes) | claim | 0.99 | 0.9955 | derived |
| [ships_science](#ships_science) | claim | 0.95 | 0.9962 | independent |
| [obs_ships_disappear](#obs_ships_disappear) | claim | 0.99 | 0.9962 | derived |
| [obs_circumnavigation_south](#obs_circumnavigation_south) | claim | 0.97 | 0.9992 | derived |
| [obs_24h_sun](#obs_24h_sun) | claim | 0.99 | 0.9997 | derived |
| [obs_circumnavigation_air](#obs_circumnavigation_air) | claim | 0.99 | 0.9997 | derived |
| [obs_circumnavigation_sea](#obs_circumnavigation_sea) | claim | 0.99 | 0.9997 | derived |
| [obs_stars_north](#obs_stars_north) | claim | 0.99 | 0.9997 | derived |
| [obs_stars_south](#obs_stars_south) | claim | 0.99 | 0.9997 | derived |
| [obs_timezones](#obs_timezones) | claim | 0.99 | 0.9997 | derived |
| [sphere_xor_flat](#sphere_xor_flat) | claim | — | 1.0000 | structural |
| [earth_is_sphere](#earth_is_sphere) | claim | — | 1.0000 | derived |
