export type Lang = 'zh' | 'en';

export interface BiText {
  zh: string;
  en: string;
}

export interface SketchCallout {
  x: number; // % from left
  y: number; // % from top
  title: BiText;
  note: BiText;
}

export interface FormStudyItem {
  code: string;
  img: string;
  title: BiText;
  verdict: 'rejected' | 'selected';
  note: BiText;
}

export interface BomItem {
  no: string;
  part: BiText;
  material: BiText;
  process: BiText;
}

export interface CmfSwatch {
  hex: string;
  code: string;
  name: BiText;
  finish: BiText;
}

export interface ProductSpec {
  label: BiText;
  value: BiText;
}

export interface ProductData {
  index: string;
  slug: 'tsuki' | 'kiri' | 'hibiki' | 'ishi';
  kanji: string;
  romaji: string;
  title: BiText;
  category: BiText;
  year: string;
  duration: BiText;
  role: BiText;
  size: string;
  mass: string;
  tagline: BiText;
  summary: BiText;
  observation: BiText;
  gesture: BiText;
  insight: BiText;
  briefConstraints: BiText[];
  sketchCallouts: SketchCallout[];
  formStudies: FormStudyItem[];
  bom: BomItem[];
  dfmNotes: BiText;
  cmfSwatches: CmfSwatch[];
  colorways: BiText[];
  specs: ProductSpec[];
}

export const PRODUCTS: ProductData[] = [
  {
    index: '01',
    slug: 'tsuki',
    kanji: '月',
    romaji: 'TSUKI',
    title: { zh: '月 TSUKI · 倾角月相无线台灯', en: 'TSUKI · Lunar-Tilt Cordless Table Lamp' },
    category: { zh: '家居电器 · 氛围照明', en: 'Home Appliance · Ambient Lighting' },
    year: '2026',
    duration: { zh: '6 周（洞察 → 参数化建模 → CMF 渲染）', en: '6 Weeks (Observation → Parametric CAD → CMF)' },
    role: { zh: '独立工业设计 · 结构堆叠 · 光追可视化', en: 'Lead Industrial Design · Mechanical Packaging · CGI' },
    size: 'Ø160 × 158 mm',
    mass: '490 g',
    tagline: {
      zh: '拨动木盘中的乳白玻璃球，让调光回到“滚转圆物”的直觉；圆片朝下嵌入浅盘即熄灯无线充电。',
      en: 'Roll the acid-etched opal globe in its wooden saucer to dim by intuition; turn the moon-disc down to switch off and Qi-charge.',
    },
    summary: {
      zh: '床头灯在睡意朦胧时最讨厌寻找细小开关或刺眼的触摸图标。TSUKI 将整颗吹制酸蚀乳白玻璃球置于旋削白蜡木浅盘中，球面镶嵌一枚微凹喷砂阳极铝“月相触点”——手指轻轻拨转球体，内部三轴倾角传感器随角度无极调节色温与照度（2200K 烛光至 2700K 阅读光）；将圆片滚入底部盘窝即归零熄灭并贴合无线充电线圈。',
      en: 'Fumbling for tiny bedside switches in the dark breaks calm before sleep. TSUKI rests a mouth-blown, acid-etched opal glass sphere inside a CNC-turned Hokkaido ash saucer. A single concave anodised aluminium moon-disc marks orientation: roll the sphere to continuously glide from 2200K candle warmth to 2700K reading light; roll the disc face-down into the dish to turn off and couple with the hidden Qi coil.',
    },
    observation: {
      zh: '深夜关灯或起夜时，人眼抗拒屏幕蓝光与高对比按键，手掌却能精准感知球面曲率与一处微小的凹陷。',
      en: 'Half-awake in a dark bedroom, eyes reject glowing icons while fingertips effortlessly locate curvature and a single tactile dimple.',
    },
    gesture: {
      zh: '下意识拨动碗中圆果 / 把器物倒扣安放（“扣下即休息”）。',
      en: 'Instinctively rolling a round fruit in a wooden bowl, and turning a vessel face-down when finished.',
    },
    insight: {
      zh: '姿态本身就是刻度——球体倾角直接映射月相盈亏般的明暗变化，无需任何旋钮、按键或数字百分比。',
      en: 'Posture becomes the scale: tilt angle maps directly to luminous phase, eliminating switches, sliders, and digital readouts.',
    },
    briefConstraints: [
      { zh: '零外露按键与接口：充电与调光全部合一于球面凹盘运动', en: 'Zero exposed buttons or ports on the globe; charging and dimming unified in one motion' },
      { zh: '不倒翁低重心：内部锂电池配重偏置，拨动后稳固停留在任意倾角', en: 'High-friction ash dish + eccentric internal battery mass holds any tilt angle without rolling off' },
      { zh: '柔和无眩光：酸蚀乳白玻璃透光率 68%，表面亮度均匀无刺眼灯珠点', en: '68% transmittance acid-etched opal glass eliminates LED hotspots completely' },
    ],
    sketchCallouts: [
      {
        x: 51,
        y: 33,
        title: { zh: '微凹阳极铝月相片', en: 'Concave Moon-Phase Disc' },
        note: { zh: 'Ø20.4 mm 盲摸定位凹窝，兼作熄灯对位触点', en: 'Ø20.4 mm thumb dimple & orientation index' },
      },
      {
        x: 61,
        y: 48,
        title: { zh: '酸蚀吹制乳白玻璃', en: 'Acid-Etched Opal Sphere' },
        note: { zh: 'Ø136 mm 柔雾漫射球面，无极倾角调光', en: 'Ø136 mm satin diffuser; tilt = brightness' },
      },
      {
        x: 63,
        y: 66,
        title: { zh: '北海道白蜡木旋削浅盘', en: 'Turned Hokkaido Ash Dish' },
        note: { zh: 'R70 球面承托窝 + 底部 2.7 mm 悬浮阴影槽', en: 'R70 spherical cradle + 2.7 mm floating shadow gap' },
      },
    ],
    formStudies: [
      {
        code: 'A',
        img: '/renders/tsuki/form_1.jpg',
        title: { zh: '高足烛台体量', en: 'Tall Pedestal Base' },
        verdict: 'rejected',
        note: { zh: '底座过高（48 mm）呈奖杯感，削弱了床头随手拨弄的亲和与稳定度。', en: '48 mm pedestal felt monumental like a trophy and raised visual centre of gravity.' },
      },
      {
        code: 'B',
        img: '/renders/tsuki/form_2.jpg',
        title: { zh: '超薄晶圆浅碟', en: 'Wafer-Thin Saucer' },
        verdict: 'rejected',
        note: { zh: '15 mm 盘厚难以容纳 Qi 发射线圈隔磁片与散热腔，球体也易滑出。', en: '15 mm dish lacked Z-depth for Qi ferrite shielding and shallow rim risked roll-out.' },
      },
      {
        code: 'C',
        img: '/renders/tsuki/form_3.jpg',
        title: { zh: '宽盘小珠比例', en: 'Oversized Dish, Small Globe' },
        verdict: 'rejected',
        note: { zh: '木盘直径过大（Ø188 mm）喧宾夺主，发光面积不足。', en: 'Ø188 mm saucer dominated bedside footprint while shrinking luminous surface.' },
      },
      {
        code: 'D',
        img: '/renders/tsuki/form_4.jpg',
        title: { zh: '定稿黄金承托比例', en: 'Final Super-Normal Proportion' },
        verdict: 'selected',
        note: { zh: 'Ø160 mm 底座配 Ø136 mm 灯球，5 mm 逆向微收腰线与 2.7 mm 底脚阴影槽刚柔平衡。', en: 'Ø160 mm dish cradling Ø136 mm globe with 5 mm inverse taper and floating shadow foot.' },
      },
    ],
    bom: [
      { no: '01', part: { zh: '月相定位触点圆片', en: 'Moon-Phase Touch Disc' }, material: { zh: '6063 铝合金', en: '6063 Aluminium Alloy' }, process: { zh: 'CNC 精车 + #180 玻璃珠喷砂暖灰阳极氧化', en: 'CNC turned + #180 bead-blast anodised' } },
      { no: '02', part: { zh: '漫射灯球外壳', en: 'Opal Diffuser Globe' }, material: { zh: '高硼硅双层乳白玻璃', en: 'Cased Borosilicate Opal Glass' }, process: { zh: '模具吹制 + 外表面氢氟酸无氟替代表面雾化', en: 'Mould-blown + satin acid-etch finish' } },
      { no: '03', part: { zh: '暖光与配重电池核', en: 'Warm-Dim LED & Gravity Core' }, material: { zh: '阻燃 PC/ABS + 2000mAh 锂电', en: 'FR PC/ABS + 2000mAh Li-ion' }, process: { zh: '双色温高显指 COB (Ra97) + 偏心配重支架', en: 'Ra97 dual-CCT COB + low-CG carrier' } },
      { no: '04', part: { zh: 'Qi 无线发射线圈', en: 'Qi Transmitter Coil' }, material: { zh: '利兹纯铜绕组 + 铁氧体隔磁片', en: 'Litz Copper + Ferrite Shield' }, process: { zh: '5W 低温恒流感应耦合', en: '5W low-thermal inductive coupling' } },
      { no: '05', part: { zh: '倾角感应与电源主板', en: 'MEMS Tilt & Power PCBA' }, material: { zh: 'FR-4 四层沉金板', en: '4-Layer ENIG FR-4 PCB' }, process: { zh: 'SMT 贴装三轴加速度计与霍尔零位开关', en: 'SMT 3-axis accelerometer & Hall switch' } },
      { no: '06', part: { zh: '实木承托浅盘', en: 'Solid Wood Cradle Saucer' }, material: { zh: 'FSC 认证北海道白蜡木', en: 'FSC Hokkaido Ash' }, process: { zh: 'CNC 数控车削 + 植物木蜡油手工擦涂', en: 'CNC lathe turned + plant wax-oil' } },
      { no: '07', part: { zh: '嵌入式防滑底圈', en: 'Recessed Foot Ring' }, material: { zh: '邵氏 50A 液态硅胶', en: 'Shore 50A Silicone' }, process: { zh: '热压成型 + 3M 背胶嵌入底槽', en: 'Compression moulded into base groove' } },
    ],
    dfmNotes: {
      zh: '灯球采用上下两半球内卡口硅胶 O 型圈盲装密封，避免外表面出现任何分模线；白蜡木底座预留 1.8 mm 壁厚余量与径向防开裂应力槽，底部暗藏侧向 USB-C 供电槽口。',
      en: 'Internal bayonet collar joins the opal glass assembly with zero exterior parting seams. Solid ash saucer incorporates internal radial stress-relief grooves against seasonal humidity warp.',
    },
    cmfSwatches: [
      { hex: '#F2EFE8', code: 'GLASS · OPAL-68', name: { zh: '酸蚀乳白玻璃', en: 'Acid-Etched Opal Glass' }, finish: { zh: '丝绸雾面 · Ra 0.8 μm', en: 'Satin matte · Ra 0.8 μm' } },
      { hex: '#C9AE8A', code: 'WOOD · ASH-01', name: { zh: '北海道原色白蜡木', en: 'Natural Hokkaido Ash' }, finish: { zh: '开放木孔植物木蜡油', en: 'Open-pore plant wax-oil' } },
      { hex: '#6B645C', code: 'ALU · WARM-GREY', name: { zh: '暖灰阳极氧化铝', en: 'Warm-Grey Anodised Al' }, finish: { zh: '#180 锆珠喷砂 + 哑光封孔', en: '#180 zircon bead-blast' } },
      { hex: '#6E4B33', code: 'WOOD · WALNUT-02', name: { zh: '北美黑胡桃木（配色版）', en: 'American Black Walnut' }, finish: { zh: '5 分消光水性清漆', en: '5-gloss waterborne matte lacquer' } },
    ],
    colorways: [
      { zh: '北海道白蜡木 Hokkaido Ash', en: 'Hokkaido Ash' },
      { zh: '北美黑胡桃 American Walnut', en: 'American Walnut' },
      { zh: '烧杉炭染橡木 Charred Sumi Oak', en: 'Charred Sumi Oak' },
    ],
    specs: [
      { label: { zh: '外形尺寸', en: 'Dimensions' }, value: { zh: 'Ø160 × 158 mm（灯球 Ø136 mm）', en: 'Ø160 × 158 mm (Globe Ø136 mm)' } },
      { label: { zh: '光通量与色温', en: 'Luminous Output' }, value: { zh: '15 – 280 lm · 2200K–2700K Warm-Dim (Ra97)', en: '15 – 280 lm · 2200K–2700K Warm-Dim (Ra97)' } },
      { label: { zh: '续航与供电', en: 'Battery & Power' }, value: { zh: '2000 mAh（最高亮 9h / 微光伴睡 72h）· 5W Qi 底座', en: '2000 mAh (9h high / 72h candle) · 5W Qi saucer' } },
      { label: { zh: '交互传感', en: 'Interaction' }, value: { zh: '三轴倾角无极调光 + 霍尔磁控自动归零休眠', en: '3-axis tilt continuous dimming + Hall zero-off' } },
    ],
  },
  {
    index: '02',
    slug: 'kiri',
    kanji: '霧',
    romaji: 'KIRI',
    title: { zh: '霧 KIRI · 直注水超声波香薰加湿器', en: 'KIRI · Rain-Basin Ultrasonic Aroma Diffuser' },
    category: { zh: '家居电器 · 空气与香氛', en: 'Home Appliance · Air & Aroma' },
    year: '2026',
    duration: { zh: '5 周（人机实验 → 曲面推演 → 体积雾渲染）', en: '5 Weeks (Ergonomics → Surfacing → Volumetric CGI)' },
    role: { zh: '独立工业设计 · 流体导槽设计 · CMF 研究', en: 'Industrial Design · Fluid Channeling · CMF' },
    size: 'Ø168 × 122 mm',
    mass: '560 g',
    tagline: {
      zh: '像给花钵添水一样从顶部浅洼直接注水，轻旋半透磨砂上盖即可无极调节雾量。',
      en: 'Pour water straight into the concave rain-basin lid like watering a flower bowl; twist the frosted shell to tune mist.',
    },
    summary: {
      zh: '传统香薰机每次加水都必须掀开沾满冷凝水的上盖，滴湿桌面。KIRI 向深泽直人 ±0 加湿器与常滑烧茶器致敬，将顶盖重塑为向中心微凹 13 mm 的“集水浅钵（Rain Basin）”——水壶直接倾倒，水流顺着阳极铝导雾管外围 1.8 mm 环形暗缝安静滑入抗菌内胆。上下壳体之间留出 1.8 mm 呼吸阴影槽，轻旋上盖即可通过霍尔编码调节出雾强弱。',
      en: 'Conventional diffusers force users to lift a condensation-soaked cover every time they refill, dripping water across the desk. Inspired by Naoto Fukasawa’s ±0 humidifier and unglazed Japanese tea ceramics, KIRI shapes its frosted polypropylene lid into a 13 mm concave Rain Basin: pour water directly on top and it drains silently through a 1.8 mm annular slot around the anodised aluminium mist chimney. Twisting the upper shell adjusts mist output.',
    },
    observation: {
      zh: '人们给水仙花盆或茶海添水时从不拆卸器皿，而是顺着敞口自然倾注；湿手按微动开关也令人不适。',
      en: 'Nobody disassembles a flower bowl before pouring water in; pressing tiny plastic buttons with damp fingers feels fussy.',
    },
    gesture: {
      zh: '提壶直注碗口 + 双手轻旋茶罐盖调整开合。',
      en: 'Pouring straight from a carafe into a shallow basin, and twisting a tea-caddy lid.',
    },
    insight: {
      zh: '把“顶盖”变成“漏斗浅钵”，把“分模腰线”变成“旋转刻度与暖光水位缝”。',
      en: 'Turn the lid itself into a calm funnel-basin, and turn the waist parting line into both rotary encoder and ambient water-glow slit.',
    },
    briefConstraints: [
      { zh: '防飞溅进水流速：环形 1.8 mm 导流缝在 120 ml/s 倾倒速度下不溢流、不呛入出雾管', en: '1.8 mm annular drain handles 120 ml/s pour rate without splashing into central mist chimney' },
      { zh: '精油耐受材料：水箱与上盖全系采用耐柑橘萜烯腐蚀的改性医疗级聚丙烯（PP）', en: 'Essential-oil resistant medical-grade polypropylene across all wetted surfaces' },
      { zh: '低于 24 dBA 睡眠静音：底部素烧陶瓷高阻尼壳体吸收 2.4 MHz 雾化与微风道共振', en: 'Sub-24 dBA acoustic floor via high-mass biscuit stoneware lower vessel' },
    ],
    sketchCallouts: [
      {
        x: 50,
        y: 35,
        title: { zh: '阳极铝导雾烟囱与 1.8 mm 环缝', en: 'Al Mist Chimney & Drain Collar' },
        note: { zh: '高于盆底 16.5 mm 防止注水倒灌入风道', en: 'Raised 16.5 mm above basin floor to prevent ingress' },
      },
      {
        x: 64,
        y: 46,
        title: { zh: 'R26 鹅卵石磨砂半透上盖', en: 'Frosted PP Rain-Basin Dome' },
        note: { zh: '旋转 0°–90° 无极控雾，VDI-24 柔雾咬花', en: '0°–90° twist mist control; VDI-24 satin texture' },
      },
      {
        x: 60,
        y: 62,
        title: { zh: '1.8 mm 腰线导光阴影槽', en: '1.8 mm Ambient Waist Gap' },
        note: { zh: '缺水时暖光慢闪提醒，日常呈温润呼吸光晕', en: 'Warm amber glow indicates operation & low water' },
      },
    ],
    formStudies: [
      {
        code: 'A',
        img: '/renders/kiri/form_1.jpg',
        title: { zh: '高耸水瓶体量', en: 'Tall Carafe Silhouette' },
        verdict: 'rejected',
        note: { zh: '高度 152 mm 导致提壶注水时抬手过高，且桌面触碰易倾倒。', en: '152 mm height forced awkward high pouring posture and raised tip-over risk.' },
      },
      {
        code: 'B',
        img: '/renders/kiri/form_2.jpg',
        title: { zh: '极扁河石体量', en: 'Ultra-Flat Stone' },
        verdict: 'rejected',
        note: { zh: '水箱有效容积不足 160 ml，无法支撑一整夜 8 小时加湿续航。', en: '86 mm height cut reservoir volume below 160 ml — short of 8-hour overnight target.' },
      },
      {
        code: 'C',
        img: '/renders/kiri/form_3.jpg',
        title: { zh: '深漏斗凹顶', en: 'Deep Funnel Crown' },
        verdict: 'rejected',
        note: { zh: '26 mm 过深凹坑积存灰尘难以擦拭，视觉上像烟灰缸。', en: '26 mm deep pit trapped dust and visually resembled an ashtray rather than a vessel.' },
      },
      {
        code: 'D',
        img: '/renders/kiri/form_4.jpg',
        title: { zh: '定稿鹅卵石浅钵比例', en: 'Final Pebble Basin' },
        verdict: 'selected',
        note: { zh: 'Ø168 × 122 mm 低重心鹅卵石曲率，13 mm 浅洼一抹即净且容纳 320 ml 水量。', en: 'Ø168 × 122 mm pebble with 13 mm wipe-clean rain basin and full 320 ml capacity.' },
      },
    ],
    bom: [
      { no: '01', part: { zh: '中央导雾与阻水环管', en: 'Central Mist Nozzle' }, material: { zh: '6061 铝合金', en: '6061 Aluminium' }, process: { zh: 'CNC 车削 + 食品级硬质阳极氧化封孔', en: 'CNC turned + hard clear anodised' } },
      { no: '02', part: { zh: '集水浅钵磨砂上壳', en: 'Rain-Basin Upper Shell' }, material: { zh: '抗精油半透均聚 PP', en: 'Translucent Homopolymer PP' }, process: { zh: '精密注塑 + VDI-24 细砂火花纹模具表面', en: 'Injection moulded, VDI-24 mould etch' } },
      { no: '03', part: { zh: '环形水位导光圈', en: 'Waist Light-Guide Ring' }, material: { zh: '光学级扩散 PC', en: 'Light-Diffusing Optical PC' }, process: { zh: '双色注塑卡入中框，暖光侧发光耦合', en: 'Side-lit warm LED optical ring' } },
      { no: '04', part: { zh: '抗菌储水内胆', en: 'Antimicrobial Water Tank' }, material: { zh: '银离子改性 PP', en: 'Ag+ Antimicrobial PP' }, process: { zh: 'R8 大圆角无死角一体注塑，易清洁', en: 'Seamless R8 easy-wipe injection cup' } },
      { no: '05', part: { zh: '2.4 MHz 压电陶瓷雾化片', en: '2.4 MHz Piezo Transducer' }, material: { zh: 'PZT 压电陶瓷 + 钛膜', en: 'PZT Ceramic + Titanium Glaze' }, process: { zh: '耐干烧电容液位检测耦合，微米级细雾', en: '5 μm ultrafine mist + dry-burn cutoff' } },
      { no: '06', part: { zh: '旋钮霍尔编码驱动主板', en: 'Rotary Hall & Driver PCBA' }, material: { zh: '防潮三防漆 FR-4', en: 'Conformal-Coated FR-4 PCB' }, process: { zh: '双极霍尔传感器读取上盖旋转角度', en: 'Dual Hall sensors read shell twist angle' } },
      { no: '07', part: { zh: '素烧砂岩陶瓷下座', en: 'Biscuit Stoneware Base' }, material: { zh: '常滑/波佐见配方陶土', en: 'Hasami Stoneware Clay' }, process: { zh: '高压注浆成型 + 1220°C 还原焰哑光半釉', en: 'Slip-cast + 1220°C satin glaze firing' } },
      { no: '08', part: { zh: '硅胶隔振防滑底圈', en: 'Vibration-Damping Foot' }, material: { zh: '邵氏 45A 硅橡胶', en: 'Shore 45A Silicone' }, process: { zh: '隔绝桌面低频共振并形成底部防水气隙', en: 'Isolates desk resonance & air intake' } },
    ],
    dfmNotes: {
      zh: '陶瓷外底座烧结收缩率（约 11.5%）通过内部 ABS 转接卡圈吸收公差，确保与注塑 PP 上盖之间的 1.8 mm 腰线缝隙均匀度控制在 ±0.15 mm 以内。',
      en: 'An internal ABS tolerance-compensating collar bridges ceramic firing shrinkage (~11.5%) to hold the 1.8 mm waist shadow gap within ±0.15 mm concentricity.',
    },
    cmfSwatches: [
      { hex: '#F2EFE9', code: 'PP · FROST-42', name: { zh: '半透雾白聚丙烯', en: 'Frosted Milky Polypropylene' }, finish: { zh: 'VDI-24 微砂咬花 · 透光率 42%', en: 'VDI-24 micro-matte · 42% trans.' } },
      { hex: '#DCD7CE', code: 'CER · HAKUJI-01', name: { zh: '白磁素烧哑光釉', en: 'Hakuji Satin Stoneware' }, finish: { zh: '保留微细陶土矿物颗粒触感', en: 'Fine mineral stoneware tactile grain' } },
      { hex: '#B6C0B8', code: 'CER · SEIJI-04', name: { zh: '青磁薄雾陶釉（配色版）', en: 'Seiji Celadon Mist Glaze' }, finish: { zh: '传统灰青还原釉消光面', en: 'Muted celadon reduction satin' } },
      { hex: '#9A958D', code: 'ALU · TITAN-MIST', name: { zh: '暖钛灰硬质阳极铝', en: 'Warm-Titanium Hard Anodised Al' }, finish: { zh: '耐精油腐蚀封孔处理', en: 'Essential-oil sealed hard anodise' } },
    ],
    colorways: [
      { zh: '白磁乳白 Hakuji Milky White', en: 'Hakuji Milky White' },
      { zh: '青磁薄雾 Seiji Celadon Mist', en: 'Seiji Celadon Mist' },
      { zh: '常滑暖砂 Tokoname Warm Sand', en: 'Tokoname Warm Sand' },
    ],
    specs: [
      { label: { zh: '外形尺寸与容量', en: 'Size & Capacity' }, value: { zh: 'Ø168 × 122 mm · 320 ml（续航 6–12 小时）', en: 'Ø168 × 122 mm · 320 ml (6–12 h runtime)' } },
      { label: { zh: '雾化频率与噪音', en: 'Atomization & Noise' }, value: { zh: '2.4 MHz 超声波细雾 · ≤ 23.5 dBA 睡眠级静音', en: '2.4 MHz ultrasonic · ≤ 23.5 dBA whisper quiet' } },
      { label: { zh: '交互方式', en: 'Controls' }, value: { zh: '顶部敞口直注水 + 旋转上盖 0°–90° 无极调雾', en: 'Direct top-pour + 0°–90° shell twist control' } },
      { label: { zh: '供电与安全', en: 'Power & Safety' }, value: { zh: '24V DC / USB-C PD 12W · 双重无水自动断电', en: 'USB-C PD 12W · Dual capacitive auto shut-off' } },
    ],
  },
  {
    index: '03',
    slug: 'hibiki',
    kanji: '響',
    romaji: 'HIBIKI',
    title: { zh: '響 HIBIKI · 玄关挂桩随身蓝牙音箱', en: 'HIBIKI · Wall-Peg & Portable Bluetooth Speaker' },
    category: { zh: '消费电子 · 家居/随身音频', en: 'Consumer Electronics · Home & Portable Audio' },
    year: '2026',
    duration: { zh: '6 周（声学堆叠 → 超椭圆曲面 → 织物着色器）', en: '6 Weeks (Acoustic Packaging → Superellipse CAD → Textile Shader)' },
    role: { zh: '独立工业设计 · 交互定义 · 声学内构与渲染', en: 'Industrial Design · Interaction · Acoustic Architecture' },
    size: '146 × 146 × 48 mm',
    mass: '385 g',
    tagline: {
      zh: '回家顺手挂上玄关木桩即自动流淌音乐并慢充；出门拎走即切换随身声场，旋转外圈铝环调节音量。',
      en: 'Hang it on the hallway ash peg when arriving home to wake music and trickle-charge; lift off to carry, twist the outer bezel for volume.',
    },
    summary: {
      zh: '作为对深泽直人 1999 年壁挂式 CD 机在无线流媒体时代的回应，HIBIKI 观察到人们进家门时“把钥匙和帆布袋挂上墙边木桩”的身体记忆。圆润超椭圆方枕音箱（n=3.5 Squircle）顶部配有一圈植鞣鞍革挂环与一枚磁吸白蜡木墙桩：挂上木桩瞬间，霍尔开关唤醒温暖的室内弥散 EQ 并接通背部隐藏触点慢充；取下木桩即可提往阳台或户外。正面无任何打断织物肌理的按键，整圈喷砂阳极铝中框即是顺滑的音量旋钮。',
      en: 'Reinterpreting Naoto Fukasawa’s 1999 Wall-Mounted CD Player for streaming life, HIBIKI builds on the bodily habit of hanging keys or a tote bag on an entryway peg when coming home. Suspended by a vegetable-tanned saddle leather loop onto a turned magnetic Hokkaido ash wall peg, an internal Hall sensor wakes warm room-filling audio and engages rear Pogo trickle-charging. Lift it off to pause or carry onto the terrace; rotate the entire perimeter aluminium bezel ring to adjust volume.',
    },
    observation: {
      zh: '便携蓝牙音箱常因忘记充电而吃灰，或因满身硅胶三防大按键显得像突兀的户外器材，融不进安静的居室墙面。',
      en: 'Portable speakers either sit forgotten with dead batteries or clash with calm interiors due to aggressive rubberized buttons.',
    },
    gesture: {
      zh: '推门回家顺手“挂上”玄关木桩；出门顺手“摘下”；像拧相机镜头环一样调音量。',
      en: 'Hanging a strap on a hallway peg upon arrival; lifting it off on departure; turning a camera lens ring.',
    },
    insight: {
      zh: '“收纳归位”即是“开机与补能”——让挂桩同时成为音箱的家、开关与充电座。',
      en: 'Putting it away IS turning it on and charging it: the wall peg becomes home, switch, and dock in one.',
    },
    briefConstraints: [
      { zh: '超椭圆黄金曲率（n=3.5）：消除四角的机械尖锐感，抓握与视觉皆如温润鹅卵方枕', en: 'n=3.5 superellipse cushion eliminates corner harshness both on wall and in palm' },
      { zh: '360° 无缝旋转外环：中框铝环通过内部光电编码器实现 ±∞ 无极阻尼旋转且具备 IPX4 防泼溅', en: 'Perimeter aluminium ring rides on low-torque PTFE bearing with optical encoder & IPX4 seal' },
      { zh: '小体积浑厚低频：52 mm 钕铁硼全频单元搭配下部跑道型无源辐射器，下潜至 62 Hz', en: '52 mm neodymium driver + racetrack passive radiator reaches 62 Hz in 48 mm depth' },
    ],
    sketchCallouts: [
      {
        x: 50,
        y: 25,
        title: { zh: '白蜡木磁吸充电墙桩', en: 'Magnetic Ash Wall Peg' },
        note: { zh: '内置 N52 磁铁触发音箱霍尔回家模式', en: 'Embedded N52 magnet triggers home EQ & wake' },
      },
      {
        x: 47,
        y: 35,
        title: { zh: '植鞣鞍革挂环', en: 'Vegetable-Tanned Leather Loop' },
        note: { zh: 'Ø6.2 mm 圆裁牛皮，随时间养出温润包浆', en: 'Ø6.2 mm rolled saddle leather ages with patina' },
      },
      {
        x: 38,
        y: 55,
        title: { zh: '旋转阳极铝音量中框', en: 'Rotary Volume Bezel Ring' },
        note: { zh: '整圈中框顺逆时针旋转调音，告别正面按键', en: 'Rotate perimeter bezel CW/CCW for volume' },
      },
    ],
    formStudies: [
      {
        code: 'A',
        img: '/renders/hibiki/form_1.jpg',
        title: { zh: '正圆水壶鼓体 (n=2.0)', en: 'Pure Circular Drum (n=2.0)' },
        verdict: 'rejected',
        note: { zh: '正圆挂在墙上过于像浴室挂钟或水壶，内部四角空间利用率低，声腔容积损失 21%。', en: 'Pure circle read like a bathroom clock and lost 21% internal acoustic enclosure volume.' },
      },
      {
        code: 'B',
        img: '/renders/hibiki/form_2.jpg',
        title: { zh: '硬朗直角方盒 (n=6.2)', en: 'Sharp Box Profile (n=6.2)' },
        verdict: 'rejected',
        note: { zh: '接近直角时外圈铝环无法实现物理旋转结构，手提握持也硌手。', en: 'Tight corners prevented mechanical rotation of a continuous outer bezel ring — Wait: inspired rotational cam study!' },
      },
      {
        code: 'C',
        img: '/renders/hibiki/form_3.jpg',
        title: { zh: '30 mm 超薄挂板', en: '30 mm Ultra-Slim Panel' },
        verdict: 'rejected',
        note: { zh: '厚度压至 30 mm 后全频单元冲程受限，人声单薄缺乏温暖共鸣。', en: '30 mm depth choked driver excursion, making vocals sound thin and boxy.' },
      },
      {
        code: 'D',
        img: '/renders/hibiki/form_4.jpg',
        title: { zh: '定稿 ±0 超椭圆方枕 (n=3.5)', en: 'Final ±0 Squircle Cushion (n=3.5)' },
        verdict: 'selected',
        note: { zh: '146×146×48 mm 超椭圆（中框微拨 ±18° 回弹调音机构），兼顾温润墙面体量与丰满声腔。', en: '146×146×48 mm squircle with ±18° spring-return rotary bezel cam and rich 0.55 L chamber.' },
      },
    ],
    bom: [
      { no: '01', part: { zh: '3D 双色混纺透声网罩', en: '3D-Knitted Acoustic Grille' }, material: { zh: '再生聚酯透声混纺纱', en: 'Recycled Acoustic Melange Yarn' }, process: { zh: '一体横机无缝飞织 + 防污疏水纳米涂层', en: 'Zero-waste 3D flat-knit + DWR stain guard' } },
      { no: '02', part: { zh: '纯铜车削声学相位锥', en: 'Copper Acoustic Phase Plug' }, material: { zh: 'C1100 紫铜', en: 'C1100 Pure Copper' }, process: { zh: '改善高频离轴扩散并导出音圈热量', en: 'Improves off-axis dispersion & heat dissipation' } },
      { no: '03', part: { zh: '52 mm 钕铁硼全频扬声器', en: '52 mm Full-Range Driver' }, material: { zh: '羊毛纸盆 + N48 钕磁路', en: 'Wool-Paper Cone + N48 Magnet' }, process: { zh: '15W 长冲程对称磁路设计', en: '15W long-throw symmetrical motor' } },
      { no: '04', part: { zh: '跑道型无源低音辐射器', en: 'Racetrack Passive Radiator' }, material: { zh: '配重钢片 + 丁基橡胶悬边', en: 'Tuned Mass + Butyl Surround' }, process: { zh: '低频下潜延伸至 62 Hz 无风噪', en: 'Extends bass to 62 Hz with zero port chuffing' } },
      { no: '05', part: { zh: '回弹式阳极铝音量外环', en: 'Spring-Return Al Volume Bezel' }, material: { zh: '6063 铝合金', en: '6063 Aluminium' }, process: { zh: '±18° 顺滑扭簧拨动调音 + 喷砂阳极氧化', en: '±18° damped spring jog ring + bead-blast' } },
      { no: '06', part: { zh: 'DSP 功放与锂电总成', en: 'DSP, BT 5.4 & Battery Pack' }, material: { zh: 'FR-4 + 2800 mAh 聚合物电芯', en: 'FR-4 + 2800 mAh Li-Po' }, process: { zh: '室内挂墙 / 随身手提双声场自适应切换', en: 'Auto wall-boundary EQ vs free-field EQ' } },
      { no: '07', part: { zh: '生物基再生树脂后音腔', en: 'Bio-ABS Rear Chamber' }, material: { zh: '65% PCR 再生阻燃 ABS', en: '65% PCR Recycled ABS' }, process: { zh: '高刚性气密超声波焊接声腔', en: 'Hermetic ultrasonic-welded acoustic shell' } },
      { no: '08', part: { zh: '植鞣鞍革挂环与白蜡木墙桩', en: 'Saddle Leather Loop & Ash Peg' }, material: { zh: '意大利植鞣牛皮 + 白蜡木', en: 'Veg-Tan Leather + Solid Ash' }, process: { zh: '墙桩内置磁吸与隐藏式墙面膨胀螺杆', en: 'Concealed wall-anchor screw + Hall trigger magnet' } },
    ],
    dfmNotes: {
      zh: '针对非正圆（n=3.5 超椭圆）外环无法 360° 整圈旋转的几何特性，工程上采用 ±18° 阻尼回弹拨环（Jog-Ring Cam）结构：顺时针轻拨升温音量、逆时针轻拨衰减，手感如高级机械快门拨杆。',
      en: 'Because a non-circular squircle cannot spin 360°, engineering uses a damped ±18° spring-return jog-ring cam: nudge clockwise to raise volume, counter-clockwise to lower, with silky camera-shutter tactility.',
    },
    cmfSwatches: [
      { hex: '#CBC4B8', code: 'TEX · LINEN-12', name: { zh: '未漂白亚麻混纺纱', en: 'Unbleached Oatmeal Melange' }, finish: { zh: '84% 声学开孔率双色立体编织', en: '84% acoustic transparency 3D weave' } },
      { hex: '#7B877B', code: 'TEX · KOKE-08', name: { zh: '京都苔庭灰绿混纺（配色版）', en: 'Kyoto Moss Melange Knit' }, finish: { zh: '抗紫外线色织原液染色纱', en: 'Solution-dyed UV-fast acoustic yarn' } },
      { hex: '#8C5B38', code: 'LTH · SADDLE-03', name: { zh: '原色植鞣马鞍革', en: 'Natural Veg-Tanned Saddle Leather' }, finish: { zh: '蜂蜡封边，随手汗与日光自然变深', en: 'Beeswax burnished; develops warm patina' } },
      { hex: '#9E9A92', code: 'ALU · RAW-WARM', name: { zh: '暖原色喷砂阳极铝', en: 'Warm Raw Anodised Aluminium' }, finish: { zh: '微米级喷砂亲肤金属触感', en: 'Silky micro-blasted matte finish' } },
    ],
    colorways: [
      { zh: '未漂白亚麻 Unbleached Linen', en: 'Unbleached Linen' },
      { zh: '苔庭灰绿 Koke Moss Weave', en: 'Koke Moss Weave' },
      { zh: '墨染炭织 Sumi Charcoal Knit', en: 'Sumi Charcoal Knit' },
    ],
    specs: [
      { label: { zh: '外形尺寸与重量', en: 'Size & Weight' }, value: { zh: '146 × 146 × 48 mm · 385 g（墙桩 Ø24 × 46 mm）', en: '146 × 146 × 48 mm · 385 g (Peg Ø24 × 46 mm)' } },
      { label: { zh: '声学配置', en: 'Acoustic System' }, value: { zh: '15W Class-D · 52 mm 全频 + 被动辐射器 · 62 Hz–20 kHz', en: '15W Class-D · 52 mm driver + passive radiator' } },
      { label: { zh: '连接与续航', en: 'Connectivity & Battery' }, value: { zh: 'Bluetooth 5.4 LE Audio / Auracast · 16 小时随身续航', en: 'Bluetooth 5.4 LE Audio · 16 h portable playback' } },
      { label: { zh: '防护等级', en: 'Ingress Protection' }, value: { zh: 'IPX4 生活防泼溅（浴室/阳台可用）', en: 'IPX4 splash-resistant for terrace & bath' } },
    ],
  },
  {
    index: '04',
    slug: 'ishi',
    kanji: '石',
    romaji: 'ISHI',
    title: { zh: '石 ISHI ·「镇纸」双路无线充电座与专注石', en: 'ISHI · Bunchin Qi2 Charger & 25-Min Focus Stone' },
    category: { zh: '消费电子 · 桌面效率与供能', en: 'Consumer Electronics · Desk Workspace' },
    year: '2026',
    duration: { zh: '4 周（桌面行为调研 → CNC 刀路倒角 → 软木复合）', en: '4 Weeks (Desk Ethnography → CNC Chamfer Study → CMF)' },
    role: { zh: '独立工业设计 · CMF 材质配比 · 渲染与 Web 3D', en: 'Industrial Design · CMF Pairing · CGI & WebGL' },
    size: '192 × 102 × 21 mm',
    mass: '420 g',
    tagline: {
      zh: '借鉴书道“文镇（镇纸）”的沉稳分量：手机正放静音快充，手机扣放自动开启 25 分钟线香式微光专注计时。',
      en: 'Weighted like a Japanese calligraphy paperweight: rest your phone face-up for 15W Qi2 charging, or face-down to start a silent 25-minute incense-line focus timer.',
    },
    summary: {
      zh: '办公桌上的充电板往往轻飘易移，插拔之间线材凌乱，闪烁的绿蓝指示灯更不断分散注意力。ISHI 取意东方书桌上的“文镇（Bunchin）”与水石，以 420 g 实心金属配重结合葡萄牙天然高密软木底座，稳如磐石。左侧微凹硅胶磁吸盘支持 15W Qi2 快充：当你想专心工作而把手机“屏幕朝下扣放”时，隐藏式光学反射传感器识别到背面朝上，自动开启无声的 25 分钟番茄钟——前棱一道 0.9 mm 暖珀色细微光线像线香一样缓慢缩短，到时柔和呼吸三次，不发出一声蜂鸣。',
      en: 'Typical plastic charging pads slide around the desk and nag with harsh blue/green LEDs. Drawing from Japanese calligraphy paperweights (Bunchin), ISHI pairs a 420 g CNC bead-blasted aluminium slab with a warm compressed Portuguese cork base. Place your phone face-up on the left magnetic dish for 15W Qi2 charging; flip your phone face-down when you want deep work, and an optical sensor detects the gesture to start a silent 25-minute focus session — a hair-thin 0.9 mm warm amber line along the front bevel slowly recedes like burning incense.',
    },
    observation: {
      zh: '开会或深度写作时，人们会本能地把手机“啪”地翻过来屏幕朝下扣在桌上，以此宣告“我现在不想被打扰”。',
      en: 'When entering deep focus or a meaningful conversation, people instinctively flip their phone face-down on the table.',
    },
    gesture: {
      zh: '翻扣手机压住桌面（如同落下镇纸）+ 随手把耳机盒丢进小浅碟。',
      en: 'Setting a heavy stone paperweight down, flipping a phone face-down, and dropping earbuds into a tray.',
    },
    insight: {
      zh: '不用打开番茄钟 App（打开手机那刻就已被通知劫持）——“扣放手机”这个物理动作本身就是专注的开始。',
      en: 'Opening a Pomodoro app exposes you to notifications; flipping the phone face-down on the stone starts focus without ever unlocking the screen.',
    },
    briefConstraints: [
      { zh: '420 g 镇纸配重感：单手拿取手机时磁吸自动脱开，底座绝不随手机被带起移位', en: '420 g weighted mass + high-friction cork ensures one-handed phone lift-off without lifting the pad' },
      { zh: '摄像头模组避让：左侧 Ø76 mm 磁吸硅胶台面微凸 0.55 mm 柔性承托，兼容主流凸起镜头模组平放扣合', en: 'Ø76 mm soft silicone island clears modern raised camera bumps in both face-up and face-down orientations' },
      { zh: '低温散热架构：CNC 整块铝合金上壳本身即是大面积被动均热板，满载温升 < 9°C', en: 'CNC aluminium top monolith acts as passive vapour-grade heat spreader (< 9°C rise at 20W total)' },
    ],
    sketchCallouts: [
      {
        x: 46,
        y: 52,
        title: { zh: '15W Qi2 磁吸承托盘', en: '15W Qi2 Magnetic Cradle' },
        note: { zh: '正面朝上快充 / 屏幕朝下扣放触发专注计时', en: 'Face-up = normal charge; face-down = 25m focus' },
      },
      {
        x: 62,
        y: 48,
        title: { zh: '5W 耳机与随身物凹窝', en: '5W Earbuds & EDC Dish' },
        note: { zh: 'R60 球面浅碟自然居中无线耳机盒或黄铜钥匙', en: 'R60 concave dimple centers earbuds or keys' },
      },
      {
        x: 51,
        y: 63,
        title: { zh: '52 mm 线香式微光计时带', en: '52 mm Incense Focus Bar' },
        note: { zh: '12 颗微孔暖珀色 LED 随 25 分钟渐次隐去', en: 'Micro-perforated warm amber bar recedes over 25m' },
      },
    ],
    formStudies: [
      {
        code: 'A',
        img: '/renders/ishi/form_1.jpg',
        title: { zh: '32 mm 厚重方砖 (R8)', en: '32 mm Thick Brick (R8)' },
        verdict: 'rejected',
        note: { zh: '厚度 32 mm 导致手腕取放手机时边缘硌手，视觉上过于笨重像移动电源。', en: '32 mm slab felt clunky like a power bank and created a tall wrist step on the desk.' },
      },
      {
        code: 'B',
        img: '/renders/ishi/form_2.jpg',
        title: { zh: '全圆弧跑道胶囊 (R45)', en: 'Full Pill Capsule (R45)' },
        verdict: 'rejected',
        note: { zh: '两端半圆过度消费电子化（类似常规果味配件），失去了“镇纸石”的建筑安定感。', en: 'Full stadium pill looked like generic tech accessories, losing architectural bunchin gravitas.' },
      },
      {
        code: 'C',
        img: '/renders/ishi/form_3.jpg',
        title: { zh: '138 mm 单盘方石', en: 'Single-Zone Square Stone' },
        verdict: 'rejected',
        note: { zh: '无法同时安放每日随身的降噪耳机盒，桌面仍需额外收纳碟。', en: 'Single pad left wireless earbuds homeless on the desk.' },
      },
      {
        code: 'D',
        img: '/renders/ishi/form_4.jpg',
        title: { zh: '定稿 R24 文镇比例', en: 'Final R24 Bunchin Monolith' },
        verdict: 'selected',
        note: { zh: '192×102×21 mm 黄金矩形（近 √3.5 舒展桌面横向比例），14.2 mm 阳极铝与 6.8 mm 软木冷暖相生。', en: '192×102×21 mm architectural slab pairing 14.2 mm bead-blasted aluminium with 6.8 mm warm cork.' },
      },
    ],
    bom: [
      { no: '01', part: { zh: '精车磁吸对位金属环', en: 'Magnetic Alignment Inlay' }, material: { zh: '香槟金阳极铝 / 黄铜', en: 'Warm Champagne Anodised Al' }, process: { zh: '0.05 mm 间隙精密镶嵌齐平', en: '0.05 mm flush press-fit inlay' } },
      { no: '02', part: { zh: '亲肤硅胶防刮承托垫', en: 'Micro-Matte Silicone Pad' }, material: { zh: '抗静电液态硅胶 (LSR)', en: 'Anti-Static LSR Silicone' }, process: { zh: '手感油无尘喷涂，保护手机玻璃背板与镜头环', en: 'Dust-repellent soft-touch coating' } },
      { no: '03', part: { zh: 'CNC 一体成型金属上壳', en: 'CNC Monolith Upper Body' }, material: { zh: '6063-T6 铝合金', en: '6063-T6 Aluminium Billet' }, process: { zh: 'CNC 五轴铣削 C1.4 高光倒角 + #180 锆珠喷砂', en: 'CNC milled C1.4 bevel + #180 bead-blast' } },
      { no: '04', part: { zh: '15W 主线圈 + 5W 副线圈', en: '15W Qi2 + 5W Dual Coils' }, material: { zh: '多股利兹铜线 + N52 磁环', en: 'Multi-Strand Litz Copper + N52' }, process: { zh: 'Qi2 MPP 磁吸精准对位高效耦合', en: 'Qi2 Magnetic Power Profile certified geometry' } },
      { no: '05', part: { zh: '双路快充与光学专注主板', en: 'Dual Qi2 & Focus Timer PCBA' }, material: { zh: '高导热铜基板 PCB', en: 'Heavy-Copper Thermal FR-4' }, process: { zh: '集成红外反射区分屏幕朝向与 12 段微光阵列', en: 'IR reflectance screen/back detector + 12-LED bar' } },
      { no: '06', part: { zh: '420 g 镇纸锌合金配重芯', en: 'Zinc-Alloy Paperweight Core' }, material: { zh: 'Zamak-5 压铸锌合金', en: 'Zamak-5 Die-Cast Zinc' }, process: { zh: '赋予沉稳书道文镇手感与低重心抗滑移', en: 'Provides authentic calligraphy paperweight heft' } },
      { no: '07', part: { zh: '葡萄牙高密天然软木底座', en: 'Compressed Natural Cork Base' }, material: { zh: 'FSC 天然橡树软木颗粒', en: 'FSC Portuguese Agglomerated Cork' }, process: { zh: '模压热固化成型 + 蜂蜡防水护面，温和不伤木桌', en: 'Heat-moulded + beeswax seal; protects wood desks' } },
    ],
    dfmNotes: {
      zh: '铝合金上壳在充电线圈正上方区域采用局部减薄 + 隐藏硅胶导磁窗开孔，避免金属涡流损耗（Eddy Current Loss），兼顾整块金属的视觉完整性与 82% 无线充电传输效率。',
      en: 'Beneath the silicone inlays, CNC pockets eliminate aluminium eddy-current shielding over the Qi2 flux path, preserving visual monolith integrity while achieving 82% wireless transfer efficiency.',
    },
    cmfSwatches: [
      { hex: '#C8C5BE', code: 'ALU · SILVER-RAW', name: { zh: '原色微珠喷砂阳极铝', en: 'Raw Bead-Blasted Anodised Al' }, finish: { zh: '本色阳极 15 μm 耐磨氧化膜', en: '15 μm natural matte anodise' } },
      { hex: '#B68B5E', code: 'BIO · CORK-PT02', name: { zh: '葡萄牙高密天然软木', en: 'Portuguese High-Density Cork' }, finish: { zh: '0.8–1.5 mm 细颗粒温润触感', en: 'Fine 0.8–1.5 mm natural cork grain' } },
      { hex: '#E5E1D8', code: 'CER · FOG-COAT', name: { zh: '白雾微弧氧化陶瓷层（配色版）', en: 'Warm Fog PEO Ceramic Coat' }, finish: { zh: '等离子体微弧氧化陶瓷肌理', en: 'Plasma electrolytic ceramic matte' } },
      { hex: '#333230', code: 'ALU · NAMBU-IRON', name: { zh: '南部铁器风深炭阳极（配色版）', en: 'Nambu Cast-Iron Dark Anodise' }, finish: { zh: '粗目喷砂模拟铸铁砂纹', en: 'Coarse grit blast evoking Nambu ironware' } },
    ],
    colorways: [
      { zh: '原色阳极铝 · 软木 Raw Al & Cork', en: 'Raw Anodised Al & Cork' },
      { zh: '白雾陶釉 · 白蜡木 Warm Fog & Ash', en: 'Warm Fog Ceramic & Ash' },
      { zh: '南部铸铁黑 · 胡桃木 Nambu Black & Walnut', en: 'Nambu Cast-Black & Walnut' },
    ],
    specs: [
      { label: { zh: '外形尺寸与配重', en: 'Dimensions & Mass' }, value: { zh: '192 × 102 × 21 mm · 420 g 重锤镇纸手感', en: '192 × 102 × 21 mm · 420 g weighted monolith' } },
      { label: { zh: '无线充电功率', en: 'Wireless Output' }, value: { zh: '左盘 15W Qi2 磁吸快充 + 右盘 5W 耳机恒温充', en: 'Left 15W Qi2 MPP + Right 5W earbuds pad' } },
      { label: { zh: '专注计时器', en: 'Focus Timer' }, value: { zh: '手机扣放自动启动 25 分钟无声微光倒计时', en: 'Flip phone face-down for silent 25-min incense bar' } },
      { label: { zh: '线材与输入', en: 'Input & Cable' }, value: { zh: 'USB-C PD 30W 输入 · 1.5 m 亚麻编织线配金属护套', en: 'USB-C PD 30W · 1.5 m braided linen cord' } },
    ],
  },
];

export function getProduct(slug: string): ProductData | undefined {
  return PRODUCTS.find((p) => p.slug === slug);
}
