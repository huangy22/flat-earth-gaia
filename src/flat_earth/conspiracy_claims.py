"""地平说的常见论据及其科学反驳。"""

from gaia.lang import claim, setting, support, compare, abduction
from .motivation import earth_is_sphere, earth_is_flat

# ═══════════════════════════════════════════════════════════════════════════
# 1. 地平线看起来是平的
# ═══════════════════════════════════════════════════════════════════════════

obs_flat_horizon = claim(
    "站在海边或平原上观察，地平线看起来是一条完美的直线，"
    "没有明显的弯曲，无论观察者朝哪个方向看都是如此。",
    title="观察：地平线看起来是平的",
    prior=0.95,
)

flat_horizon_science = claim(
    "地球赤道半径约6,378 km，站在海拔2 m处的观察者视野范围约5 km。"
    "在5 km的弧长上，地球曲率导致的偏差仅约2 m（约0.04%），"
    "远低于人眼的分辨能力。即使在10 km高空的飞机上，"
    "地平线的曲率也仅约0.2°，需要大视场角才能察觉。"
    "当观测高度超过约20 km时（如高空气球），曲率在照片中清晰可见。",
    title="科学解释：地球半径太大，近距离曲率不可见",
    prior=0.95,
)

alt_horizon_flat = claim(
    "地平线看起来是平的，因为地球本身就是平的——"
    "如果地球是球体，我们应该能看到弯曲的地平线。",
    title="地平说解释：地平线平直证明地球是平的",
    prior=0.05,
)

_sh_horizon = support(
    [flat_horizon_science], obs_flat_horizon,
    reason="球形地球的几何计算预测地面5 km范围内曲率低于肉眼分辨率，与观察一致",
    prior=0.95,
)
_sa_horizon = support(
    [alt_horizon_flat], obs_flat_horizon,
    reason="地平说认为平直地平线直接证明地球是平的",
    prior=0.10,
)
_sc_horizon = compare(
    flat_horizon_science, alt_horizon_flat, obs_flat_horizon,
    reason=(
        "@flat_horizon_science 通过几何计算定量解释了为什么曲率不可见，"
        "且预测高空可见曲率（已被高空气球验证）。"
        "@alt_horizon_flat 无法解释高空气球照片中明显的曲率。"
    ),
    prior=0.95,
)
_s_horizon = abduction(_sh_horizon, _sa_horizon, _sc_horizon,
    reason="球形地球模型完整解释了地平线平直现象，且预测了可验证的高空曲率")

# ═══════════════════════════════════════════════════════════════════════════
# 2. "水往低处流"——水面总是平的
# ═══════════════════════════════════════════════════════════════════════════

obs_water_level = claim(
    "日常观察中，湖泊、水池等静止水面看起来是完全平坦的，"
    "水总是找到自己的水平面（water finds its level）。",
    title="观察：静止水面看起来是平的",
    prior=0.95,
)

water_level_science = claim(
    "根据万有引力定律，地球表面的重力指向地心方向。"
    "静止水体的表面与等势面（等重力位面）一致，在球形地球上等势面是球面。"
    "大尺度水体确实是弯曲的：大地测量学精确测量显示，"
    "贝德福德水平实验（Bedford Level Experiment）在9.7 km距离上"
    "水面曲率约7.4 m——Alfred Russel Wallace在1870年的实验中"
    "精确测量到了这一曲率偏差，驳斥了Rowbotham的地平说主张。",
    title="科学解释：重力使水面呈球面",
    prior=0.95,
)

alt_water_flat = claim(
    "水面总是平的证明地球是平的——如果地球是球体，"
    "水不可能'粘'在球面上，应该流到最低点聚集。",
    title="地平说解释：水面平坦证明地表平坦",
    prior=0.05,
)

_sh_water = support(
    [water_level_science], obs_water_level,
    reason="万有引力使水面呈球面等势面，小尺度上表现为'平坦'",
    prior=0.95,
)
_sa_water = support(
    [alt_water_flat], obs_water_level,
    reason="地平说认为水面平坦直接证明地表平坦",
    prior=0.10,
)
_sc_water = compare(
    water_level_science, alt_water_flat, obs_water_level,
    reason=(
        "@water_level_science 用万有引力和等势面理论解释了水的行为，"
        "且贝德福德水平实验在9.7 km距离上实测到7.4 m曲率偏差。"
        "@alt_water_flat 混淆了'水平'和'平面'。"
    ),
    prior=0.95,
)
_s_water = abduction(_sh_water, _sa_water, _sc_water,
    reason="引力等势面理论完整解释了水的行为，且有实验验证")

# ═══════════════════════════════════════════════════════════════════════════
# 3. 看不到地球曲率
# ═══════════════════════════════════════════════════════════════════════════

obs_no_visible_curvature = claim(
    "从商业飞机巡航高度（约10-12 km）向窗外看，"
    "地平线仍然看起来基本平直，感觉不到地球在弯曲。",
    title="观察：飞机高度看不到明显曲率",
    prior=0.95,
)

curvature_science = claim(
    "在10-12 km高度，地平线到观察者的视角偏差约3.2°，曲率弯曲约0.2°，"
    "通过飞机的小窗口（视场角约30-40°）几乎无法察觉。"
    "然而高空气球在30-40 km高度拍摄的照片和视频中，曲率清晰可见。"
    "2012年Felix Baumgartner从39 km高空跳伞时的摄像机清晰记录了"
    "弯曲的地平线。国际空间站（ISS，高度约408 km）的实时视频流"
    "则展示了完整的球形地球。",
    title="科学解释：曲率在更高海拔处清晰可见",
    prior=0.95,
)

alt_curvature_hidden = claim(
    "所有声称展示地球曲率的高空照片和视频都使用了鱼眼镜头"
    "制造弯曲效果，或者直接是CGI合成的虚假图像。",
    title="地平说解释：高空照片都是鱼眼镜头/CGI伪造",
    prior=0.03,
)

_sh_curv = support(
    [curvature_science], obs_no_visible_curvature,
    reason="球形地球模型定量预测飞机高度曲率仅0.2°，不可见",
    prior=0.95,
)
_sa_curv = support(
    [alt_curvature_hidden], obs_no_visible_curvature,
    reason="地平说认为所有高空曲率证据都是伪造的",
    prior=0.05,
)
_sc_curv = compare(
    curvature_science, alt_curvature_hidden, obs_no_visible_curvature,
    reason=(
        "@curvature_science 定量解释了不同高度的曲率可见度。"
        "@alt_curvature_hidden 无法解释非鱼眼镜头在高空同样显示曲率，"
        "也无法解释ISS 24/7实时直播中持续可见的球形地球。"
    ),
    prior=0.95,
)
_s_curvature = abduction(_sh_curv, _sa_curv, _sc_curv,
    reason="球形模型精确预测了曲率与海拔的关系，且被多独立来源验证")

# ═══════════════════════════════════════════════════════════════════════════
# 4. 南极冰墙
# ═══════════════════════════════════════════════════════════════════════════

obs_antarctica_restricted = claim(
    "普通人很难前往南极洲内陆，各国政府通过《南极条约》限制了"
    "对南极的访问。地平说认为这是为了阻止人们发现'冰墙'真相。",
    title="观察：南极访问受限",
    prior=0.80,
)

antarctica_science = claim(
    "《南极条约》（1959年签署，1961年生效）的目的是保护南极环境和"
    "促进科学研究合作，而非隐藏地球形状。截至2024年，"
    "30个国家在南极洲运营约70个科学考察站，每年约有5,000名科研人员"
    "在南极工作。此外，每年约有超过100,000名游客通过商业旅游公司"
    "访问南极半岛。多人已完成南极洲的横穿和环绕——包括2018-19年"
    "Colin O'Brady的无辅助独自横穿南极洲（1,500 km），"
    "以及多次环南极航行。南极洲面积约1,420万平方公里，"
    "是一个真实的大陆，而非无限延伸的冰墙。",
    title="科学解释：南极条约保护环境，南极可正常访问",
    prior=0.95,
)

alt_ice_wall = claim(
    "南极洲不是一个大陆，而是环绕平面地球边缘的冰墙。"
    "各国政府合谋通过《南极条约》阻止人们发现真相。"
    "所有声称横穿南极或到达过南极点的人都在撒谎。",
    title="地平说解释：南极是冰墙，政府合谋隐瞒",
    prior=0.02,
)

_sh_ant = support(
    [antarctica_science], obs_antarctica_restricted,
    reason="南极条约和科考站数据解释了南极访问限制的真实原因",
    prior=0.90,
)
_sa_ant = support(
    [alt_ice_wall], obs_antarctica_restricted,
    reason="地平说认为南极条约是掩盖冰墙的阴谋",
    prior=0.05,
)
_sc_ant = compare(
    antarctica_science, alt_ice_wall, obs_antarctica_restricted,
    reason=(
        "@antarctica_science 提供了完整的历史背景和数据："
        "70个考察站、5,000名年均科研人员、100,000+年均游客。"
        "@alt_ice_wall 需要30个签约国全部参与阴谋，且10万+游客全部被骗。"
    ),
    prior=0.95,
)
_s_antarctica = abduction(_sh_ant, _sa_ant, _sc_ant,
    reason="南极条约的环保目的有充分历史记录，南极可被正常访问")

# ═══════════════════════════════════════════════════════════════════════════
# 5. 船只在地平线消失的方式
# ═══════════════════════════════════════════════════════════════════════════

obs_ships_disappear = claim(
    "从海岸观察远去的船只，船体从底部开始逐渐消失在地平线以下，"
    "最后只能看到桅杆顶部，直至完全消失。这一现象自古希腊时代"
    "就被亚里士多德记录。",
    title="观察：船只从底部开始消失在地平线",
    prior=0.99,
)

ships_science = claim(
    "船只从底部消失是地球曲率的直接证据。在球面上，"
    "远处物体的下部会被曲率遮挡。以海拔2 m的观察者为例，"
    "距离约5 km处地球表面下降约2 m，恰好足以遮挡船体。"
    "使用望远镜可以延长观察距离但不能使已消失的船体重新出现——"
    "因为它们确实被地球曲面遮挡了。",
    title="科学解释：球面曲率遮挡船体下部",
    prior=0.95,
)

alt_ships_perspective = claim(
    "船只消失只是因为透视效果和人眼分辨率有限——"
    "用足够强的望远镜或长焦镜头总能把'消失'的船只重新看到。",
    title="地平说解释：透视效果导致船只'消失'",
    prior=0.05,
)

_sh_ships = support(
    [ships_science], obs_ships_disappear,
    reason="球面几何精确预测了船只从底部消失的现象",
    prior=0.95,
)
_sa_ships = support(
    [alt_ships_perspective], obs_ships_disappear,
    reason="地平说认为船只消失只是透视效果",
    prior=0.10,
)
_sc_ships = compare(
    ships_science, alt_ships_perspective, obs_ships_disappear,
    reason=(
        "@ships_science 预测船只从底部先消失，与实际观察完全一致。"
        "@alt_ships_perspective 无法解释为什么总是底部先消失"
        "（透视效果应是整体等比缩小），也无法解释用望远镜放大后下部仍不可见。"
    ),
    prior=0.95,
)
_s_ships = abduction(_sh_ships, _sa_ships, _sc_ships,
    reason="底部先消失是球面遮挡的独特预测，透视效果无法产生此现象")

# ═══════════════════════════════════════════════════════════════════════════
# 6. 太空照片是伪造的
# ═══════════════════════════════════════════════════════════════════════════

obs_space_photos = claim(
    "NASA和其他航天机构发布了大量从太空拍摄的地球照片，"
    "包括1972年阿波罗17号拍摄的著名'蓝色弹珠'照片，"
    "均显示地球是一个球体。",
    title="观察：太空照片显示地球是球体",
    prior=0.99,
)

space_photos_science = claim(
    "地球的球形照片来自多个独立来源：NASA（美国）、ESA（欧洲）、"
    "JAXA（日本）、CNSA（中国）、ISRO（印度）、Roscosmos（俄罗斯）"
    "等机构的卫星和载人航天任务，以及SpaceX等私营公司的任务。"
    "中国的风云系列气象卫星、嫦娥探月工程的返回途中照片，"
    "以及国际空间站的24/7实时视频流，都独立确认了地球的球形。"
    "任何业余无线电爱好者都可以接收气象卫星的下行链路信号并"
    "自行合成地球图像。",
    title="科学解释：多国独立航天器确认地球球形",
    prior=0.98,
)

alt_photos_cgi = claim(
    "所有太空照片都是NASA用CGI合成的，其他国家的航天机构"
    "也参与了这一全球性欺骗。国际空间站的'实时视频'也是在"
    "绿幕前拍摄的特效。",
    title="地平说解释：所有太空照片都是CGI伪造",
    prior=0.01,
)

_sh_photos = support(
    [space_photos_science], obs_space_photos,
    reason="多国独立航天机构和业余爱好者提供了一致的球形地球照片",
    prior=0.95,
)
_sa_photos = support(
    [alt_photos_cgi], obs_space_photos,
    reason="地平说认为所有太空照片都是CGI造假",
    prior=0.02,
)
_sc_photos = compare(
    space_photos_science, alt_photos_cgi, obs_space_photos,
    reason=(
        "@space_photos_science 指出球形地球照片来自政治上独立甚至对立的多个国家，"
        "且业余无线电爱好者可独立接收卫星信号验证。"
        "@alt_photos_cgi 需要假设所有航天国家（包括冷战对手）全部造假。"
    ),
    prior=0.98,
)
_s_photos = abduction(_sh_photos, _sa_photos, _sc_photos,
    reason="多国独立来源和业余验证排除了全球性CGI造假的可能")

# ═══════════════════════════════════════════════════════════════════════════
# 汇总：所有地平说论据都有科学解释 → 支持地球是球体
# ═══════════════════════════════════════════════════════════════════════════

all_claims_debunked = claim(
    "地平说的六大常见论据——地平线平直、水面平坦、看不到曲率、"
    "南极冰墙、船只消失方式、太空照片是伪造——全部有完整的科学解释，"
    "且这些解释与球形地球模型完全一致。没有任何一条地平说论据"
    "需要地球是平的来解释。",
    title="所有地平说论据均已被科学反驳",
)

_s_all_debunked = support(
    [flat_horizon_science, water_level_science, curvature_science,
     antarctica_science, ships_science, space_photos_science],
    all_claims_debunked,
    reason=(
        "六条地平说论据分别被独立的科学解释所驳斥："
        "@flat_horizon_science（几何计算）、@water_level_science（万有引力）、"
        "@curvature_science（高度与曲率关系）、@antarctica_science（南极条约与考察站数据）、"
        "@ships_science（球面遮挡）、@space_photos_science（多国独立卫星照片）。"
    ),
    prior=0.90,
)

_s_debunked_supports_sphere = support(
    [all_claims_debunked],
    earth_is_sphere,
    reason=(
        "如果@all_claims_debunked成立——即地平说的所有'证据'都有"
        "自然科学解释——那么地平说就丧失了全部的证据支撑，"
        "进一步支持地球是球体的结论。"
    ),
    prior=0.85,
)
