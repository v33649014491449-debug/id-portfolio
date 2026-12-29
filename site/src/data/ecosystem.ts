import type { BiText } from './products';

export interface ResourceItem {
  name: string;
  url: string;
  tag: string;
  desc: BiText;
}

export interface PipelineStage {
  id: string;
  num: string;
  title: BiText;
  subtitle: BiText;
  cases: ResourceItem[];
  github: ResourceItem[];
  skills: ResourceItem[];
  aesthetics: ResourceItem[];
}

export const PIPELINE_STAGES: PipelineStage[] = [
  {
    id: 'ideation',
    num: 'STAGE 01',
    title: { zh: '行为观察、洞察与概念手绘', en: 'Observation, Insight & Concept Sketching' },
    subtitle: {
      zh: '深泽直人「Without Thought」行为考古 → 设计简报（Brief）→ 透视草图与原型收敛',
      en: 'Naoto Fukasawa "Without Thought" ethnography → Design Brief → Perspective ideation & archetype distillation',
    },
    cases: [
      {
        name: 'MUJI Wall-Mounted CD Player · 深泽直人 (1999)',
        url: 'https://www.moma.org/collection/works/82147',
        tag: 'MoMA Permanent Collection',
        desc: {
          zh: '借用厨房换气扇“拉绳启动”的身体记忆，把电源线变成开关，让设计溶解在下意识动作里。',
          en: 'Borrows the kitchen exhaust-fan pull-cord memory so the power cord itself acts as the on/off switch.',
        },
      },
      {
        name: 'Super Normal · Jasper Morrison & Naoto Fukasawa (2006)',
        url: 'https://jaspermorrison.com/projects/exhibitions/super-normal',
        tag: 'Exhibition & Manifesto',
        desc: {
          zh: '200 件匿名日常器物策展：真正耐看的设计不靠标新立异抢夺视线，而是安静融入生活空气。',
          en: '200 everyday anonymous objects proving that quiet, unpretentious archetypes outlast novelty.',
        },
      },
      {
        name: 'ISSEY MIYAKE TWELVE Watch · 深泽直人 (2005)',
        url: 'https://naotofukasawa.com',
        tag: 'Form = Function',
        desc: {
          zh: '表盘删去全部数字与刻度，直接用十二边形内表圈的折角指示 12 个钟点——几何结构本身即信息。',
          en: 'Deletes dial numerals completely; a 12-sided polygonal inner bezel makes geometry itself read the hours.',
        },
      },
      {
        name: 'BALMUDA The Toaster · 寺尾玄',
        url: 'https://www.balmuda.com',
        tag: 'Experience-Driven',
        desc: {
          zh: '先定义“雨天欧洲面包房的香气体验”，再推导 5cc 蒸汽管路与克制复古视窗比例。',
          en: 'Starts from sensory memory of crisp artisan bread before engineering the 5cc steam chamber.',
        },
      },
    ],
    github: [
      {
        name: 'cooperhewitt/collection',
        url: 'https://github.com/cooperhewitt/collection',
        tag: 'CC0 Museum Dataset',
        desc: {
          zh: '史密森尼库珀·休伊特设计博物馆逾 21 万件工业与装饰设计藏品 JSON 元数据，适合搭建个人形态检索库。',
          en: 'CC0 metadata for 210,000+ Cooper Hewitt Smithsonian Design Museum industrial design objects.',
        },
      },
      {
        name: 'Acly/krita-ai-diffusion',
        url: 'https://github.com/Acly/krita-ai-diffusion',
        tag: 'Sketch → Concept',
        desc: {
          zh: '开源 Krita 实时线稿控制插件（Scribble / Lineart ControlNet），手绘透视线稿秒级探索不同材质体量。',
          en: 'Open-source Krita plugin with live ControlNet Lineart/Scribble for rapid industrial sketch exploration.',
        },
      },
      {
        name: 'comfyanonymous/ComfyUI',
        url: 'https://github.com/comfyanonymous/ComfyUI',
        tag: 'Node Ideation Pipeline',
        desc: {
          zh: '节点式可控视觉工作流，配合 ControlNet Depth/Canny 与 IP-Adapter 保持草图透视严谨迁移 CMF。',
          en: 'Modular node workflow pairing Depth/Lineart ControlNet with IP-Adapter for CMF moodboards.',
        },
      },
      {
        name: 'sebastiaanbeek/Product-Design-Resources',
        url: 'https://github.com/sebastiaanbeek/Product-Design-Resources',
        tag: 'Curated Directory',
        desc: {
          zh: '产品设计方法论、人机调研、排版网格与作品集参考开源索引。',
          en: 'Curated open-source directory of product design methods, grids, and research toolkits.',
        },
      },
    ],
    skills: [
      {
        name: 'Behavioral Ethnography · 下意识行为田野观察',
        url: 'https://www.designkit.org',
        tag: 'Core ID Skill',
        desc: {
          zh: '随身记录人们“倚靠、搁置、顺手挂、倒扣”的 50 张自然姿态照片，提炼一句话行为洞察。',
          en: 'Capture 50 candid photos of how people rest, hang, and flip objects without thinking; distill 1-line insights.',
        },
      },
      {
        name: '2-Point Perspective & Ellipses · 严谨椭圆与两点透视手绘',
        url: 'https://sketch-a-day.com',
        tag: 'Spencer Nugent / Eissen',
        desc: {
          zh: '掌握中轴线、透视方体切分、截面轮廓线（Contour Lines）与落影，表达毫米级倒角转折。',
          en: 'Master minor-axis ellipses, cross-section contour lines, and cast shadows to communicate R-fillets.',
        },
      },
    ],
    aesthetics: [
      {
        name: '《设计中的设计》原研哉 · Designing Design (Kenya Hara)',
        url: 'https://www.lars-mueller-publishers.com',
        tag: 'Essential Book',
        desc: {
          zh: '理解日本美学中的「白（Shiro）」与「空（Emptiness）」——留出容器让使用者投射自身感受，以及“未知化（Exformation）”。',
          en: 'Explores Japanese "Emptiness" (utsuwa) vs Western simplicity, and "Exformation" of everyday objects.',
        },
      },
      {
        name: 'Japan Good Design Award (G-Mark) 历年百佳库',
        url: 'https://www.g-mark.org',
        tag: 'Daily 30m Archive',
        desc: {
          zh: '日本工业设计最高坐标（尤其家电与生活日用品分类），学习评委评语如何评价“恰到好处的克制”。',
          en: 'Filter G-Mark Best 100 appliances to study how jury citations evaluate restraint and social utility.',
        },
      },
    ],
  },
  {
    id: 'modeling',
    num: 'STAGE 02',
    title: { zh: '参数化与硬表面 CAD 曲面建模', en: 'Parametric & Hard-Surface 3D Modeling' },
    subtitle: {
      zh: 'Blender 4.5 Python (bpy) 参数化建模 / B-Rep 代码 CAD → 分模阴影槽 → 圆角阶梯与爆炸装配体',
      en: 'Blender 4.5 bpy procedural surfacing & B-Rep code CAD → Shadow-gap parting seams → Fillet hierarchy & BOM',
    },
    cases: [
      {
        name: '±0 Humidifier Ver.3 · 深泽直人',
        url: 'https://www.moma.org/collection/works/100297',
        tag: 'G2 Curvature Classic',
        desc: {
          zh: '无缝圆润的环形水滴连续曲率（G2 曲率连续），连分模线都精准藏进底脚与顶口转折处。',
          en: 'Masterclass in G2 curvature continuity and hiding injection-mould parting seams in natural shadow transitions.',
        },
      },
      {
        name: 'Teenage Engineering Field Series (TP-7 / OP-1 Field)',
        url: 'https://teenage.engineering',
        tag: 'CNC Precision & BOM',
        desc: {
          zh: '极致的 CNC 铝合金倒角比例、旋钮滚花模数与机械摇臂公差表达，现代消费电子硬表面标杆。',
          en: 'Benchmark for CNC aluminium chamfer ratios, knurl pitch, and mechanical tolerances in consumer electronics.',
        },
      },
      {
        name: 'Braun Dieter Rams Archive (SK 4 / T 3 / ET 66)',
        url: 'https://rams-foundation.org',
        tag: 'Grid & Radius Discipline',
        desc: {
          zh: '开孔阵列、圆角半径与壳体比例严守数学模数，证明几何秩序是耐看五十年的底层密码。',
          en: 'Mathematical grille arrays and disciplined corner radii demonstrating 50-year geometric longevity.',
        },
      },
    ],
    github: [
      {
        name: 'gumyr/build123d',
        url: 'https://github.com/gumyr/build123d',
        tag: 'Python B-Rep CAD',
        desc: {
          zh: '基于 OpenCascade 内核的现代 Python 参数化实体 CAD，真 G2 圆角、抽壳、装配与 STEP 制造工程图导出。',
          en: 'Modern Python OpenCascade B-Rep CAD supporting true engineering fillets, shelling, assemblies, and STEP export.',
        },
      },
      {
        name: 'CadQuery/cadquery',
        url: 'https://github.com/CadQuery/cadquery',
        tag: 'Parametric STEP Engine',
        desc: {
          zh: '链式选择器参数化机械/产品建模库（如 .edges("|Z").fillet(2.0)），适合快速生成多规格族系零件。',
          en: 'Fluent selector-based Python CAD library ideal for parametric enclosures, bosses, and snap-fits.',
        },
      },
      {
        name: 'princeton-vl/infinigen',
        url: 'https://github.com/princeton-vl/infinigen',
        tag: 'Procedural bpy Reference',
        desc: {
          zh: '普林斯顿开源纯 bpy 程序化三维生成框架（含灯具、小家电参数化生成器），代码化硬表面最佳范本。',
          en: 'Princeton’s procedural Blender Python framework featuring parametric lamps and home appliances.',
        },
      },
      {
        name: 'hlorus/CAD_Sketcher & machin3io/MACHIN3tools',
        url: 'https://github.com/hlorus/CAD_Sketcher',
        tag: 'Blender ID Add-ons',
        desc: {
          zh: '在 Blender 内引入 SolveSpace 尺寸约束草图求解器与高效法线/倒角清理工具流。',
          en: 'Brings parametric constraint-based 2D sketching and clean hard-surface shading tools into Blender.',
        },
      },
      {
        name: 'donmccurdy/glTF-Transform & zeux/meshoptimizer',
        url: 'https://github.com/donmccurdy/glTF-Transform',
        tag: 'GLB Web Optimization',
        desc: {
          zh: '工业级 GLB 网格压缩、纹理重采样与材质合并 CLI，让复杂装配体在求职网页秒开。',
          en: 'CLI & SDK pipeline to inspect, weld, and compress GLB assemblies for instant browser loading.',
        },
      },
    ],
    skills: [
      {
        name: 'ahujasid/blender-mcp & arjun988/blender-skills',
        url: 'https://github.com/ahujasid/blender-mcp',
        tag: 'Agent MCP / Skill',
        desc: {
          zh: '让 AI Agent 通过 MCP 直接操控 Blender Python API 构建硬表面几何、校验法线并自动多视角审视修正。',
          en: 'Connects AI agents directly to Blender via MCP for closed-loop procedural modeling and visual QA.',
        },
      },
      {
        name: 'industrial-design-portfolio (内置项目专属 Skill)',
        url: 'https://github.com/KhronosGroup/glTF-Blender-IO',
        tag: 'Included in .agents/skills/',
        desc: {
          zh: '本仓库自带完整 SKILL.md：封装毫米制回转/超椭圆扫掠、内部 BOM 埋点与带爆炸向量的 GLB 导出规范。',
          en: 'Bundled in this repo: codifies mm-scale superellipse sweeps, internal BOM tagging, and exploded GLB export.',
        },
      },
    ],
    aesthetics: [
      {
        name: 'G2 曲率连续与斑马纹（Zebra Stripes）高光诊断训练',
        url: 'https://productdesignonline.com',
        tag: 'Surfacing Craft',
        desc: {
          zh: '拒绝生硬 G1 相切折痕：用超椭圆（n=3.2~3.8）替代普通圆角矩形，观察高光带如水流般顺滑过渡。',
          en: 'Replace flat G1 tangency with n=3.5 superellipses so studio specular highlights glide without kinks.',
        },
      },
      {
        name: 'Vitra Design Museum Online Collection',
        url: 'https://collection.design-museum.de',
        tag: 'Form Archetypes',
        desc: {
          zh: '拆解经典灯具、音响与家具的分件逻辑（底座阴影槽高度、壳体拔模斜度与紧固件隐藏手法）。',
          en: 'Study shadow-gap heights, draft angles, and concealed fastener architecture across 20th-century icons.',
        },
      },
    ],
  },
  {
    id: 'rendering',
    num: 'STAGE 03',
    title: { zh: 'CMF 色彩材质工艺与光追棚拍渲染', en: 'CMF Engineering & Ray-Traced Studio Rendering' },
    subtitle: {
      zh: '线性色彩校准 → Principled BSDF v2 真实微肌理配方 → 4.5:1 柔光棚拍与负补光黑卡 → AgX 色貌映射',
      en: 'Scene-linear calibration → Principled BSDF v2 micro-textures → 4.5:1 softbox + negative fill → AgX color science',
    },
    cases: [
      {
        name: 'Industrial Facility (Sam Hecht & Kim Colin)',
        url: 'https://industrialfacility.co.uk',
        tag: 'MUJI Partner Studio',
        desc: {
          zh: '暖灰无缝背景纸、85–120mm 长焦克制透视、柔和漫射顶光——把普通塑料与金属拍出博物馆静物感。',
          en: 'Warm stone backdrops, compressed 95mm perspective, and quiet diffused highlights for MUJI & Herman Miller.',
        },
      },
      {
        name: 'Nothing Design CMF & Transparency Staging',
        url: 'https://nothing.tech',
        tag: 'Internal Aesthetics',
        desc: {
          zh: '把内部线圈、磁环与主板当作可见的视觉构图元素精心排布配色，启发极具说服力的爆炸图渲染。',
          en: 'Treats internal copper coils, magnets, and PCBs as deliberate graphic compositions.',
        },
      },
      {
        name: 'Will Gibbons · KeyShot-to-Blender Product Lighting',
        url: 'https://willgibbons.com',
        tag: 'Studio Lighting Benchmark',
        desc: {
          zh: '用三盏克制面光 + 一块负补光吸光黑卡塑造白色/半透材质轮廓，杜绝“白产品融进白背景”的新手通病。',
          en: 'Uses controlled softbox gradients and negative-fill flags so white matte products hold crisp edges.',
        },
      },
    ],
    github: [
      {
        name: 'Poly-Haven/Public-API & agmmnn/polydown',
        url: 'https://github.com/Poly-Haven/Public-API',
        tag: 'CC0 HDRIs & PBR',
        desc: {
          zh: '免密钥获取数百套 CC0 影棚 HDRI 与 4K 木纹/石材/织物扫描 PBR 材质库。',
          en: 'Keyless open API and CLI downloader for CC0 studio HDRIs and scanned 4K PBR textures.',
        },
      },
      {
        name: 'leomoon-studios/leomoon-lightstudio',
        url: 'https://github.com/leomoon-studios/leomoon-lightstudio',
        tag: 'Interactive Light Rig',
        desc: {
          zh: 'Blender 开源类 KeyShot HDRI 交互布光插件：直接在模型表面点击高光落点反推柔光箱位置。',
          en: 'Open-source KeyShot-style studio light rig add-on for interactive highlight placement in Blender.',
        },
      },
      {
        name: 'CGArtPython/blender_plus_python & huanngzh/bpy-renderer',
        url: 'https://github.com/CGArtPython/blender_plus_python',
        tag: 'Batch Render Automation',
        desc: {
          zh: '纯代码自动化多视角相机阵列、360° 转台与多配色（Colorways）无人值守批处理渲染参考。',
          en: 'Automated multi-angle camera framing, turntables, and batch colorway rendering scripts.',
        },
      },
    ],
    skills: [
      {
        name: 'Principled BSDF v2 Micro-Roughness & SSS Tuning',
        url: 'https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html',
        tag: 'Material Engineering',
        desc: {
          zh: '任何真实工业材料都不是纯色滑面：为 PP 加 VDI 微凹凸（0.04），为乳白玻璃开启次表面散射（SSS），为织物加 Sheen 边缘绒光。',
          en: 'Add VDI mould micro-bump to plastics, Subsurface Scattering to opal glass, and Sheen to acoustic textiles.',
        },
      },
      {
        name: 'AgX Color Management & Linear Albedo Calibration',
        url: 'https://docs.blender.org/manual/en/latest/render/color_management.html',
        tag: 'Color Science Skill',
        desc: {
          zh: '严格执行 sRGB→Linear 2.4 幂次转换与 AgX 色调映射，高光暖光过曝时平滑退饱和而不偏黄死白。',
          en: 'Convert perceptual hex colors to scene-linear and pair with AgX so warm LED highlights roll off like film.',
        },
      },
    ],
    aesthetics: [
      {
        name: '《CMF Design》Liliana Becerra &《Making It》Chris Lefteri',
        url: 'https://frameweb.com',
        tag: 'CMF Bible',
        desc: {
          zh: '系统建立色彩、触感、注塑/阳极/素烧陶瓷工艺可行性知识库，告别“好看但做不出来”的伪材质。',
          en: 'Grounds color, material, and finish choices in real manufacturing processes (anodising, slip-casting, VDI).',
        },
      },
      {
        name: '“照片级临摹渲染（Photo-Match Study）”每周一练',
        url: 'https://ifdesign.com/en/winner-ranking',
        tag: 'Visual Calibration',
        desc: {
          zh: '挑一张 iF 金奖实拍图，在 Cycles 中 1:1 还原它的光比、阴影软硬与倒角高光宽度，迅速拉升眼力。',
          en: 'Pick one real iF Gold product photo each week and match its shadow softness and bevel highlight width 1:1.',
        },
      },
    ],
  },
  {
    id: 'website',
    num: 'STAGE 04',
    title: { zh: '交互 3D 展台与双语求职作品集网站', en: 'Interactive 3D Web Showcase & Bilingual Portfolio' },
    subtitle: {
      zh: 'Astro 静态双语架构 + Three.js 实时爆炸拆解展台 + 日式留白栅格 + 一键导出求职 PDF 与 CI/CD 部署',
      en: 'Astro static i18n + Three.js real-time exploded assembly viewer + Japanese "Ma" grid + Print PDF & CI/CD',
    },
    cases: [
      {
        name: 'Naoto Fukasawa Design Official Archive',
        url: 'https://naotofukasawa.com',
        tag: 'Editorial Restraint',
        desc: {
          zh: '极致干净的网格与呼吸感留白（間 / Ma），不靠花哨动效抢戏，让产品本身的光影与材质说话。',
          en: 'Demonstrates how generous whitespace ("Ma") and quiet typography elevate industrial objects.',
        },
      },
      {
        name: 'Umeå Institute of Design (UID) Graduate Portfolios',
        url: 'https://www.umu.se/en/umea-institute-of-design/',
        tag: 'Hiring Gold Standard',
        desc: {
          zh: '全球顶尖工业设计院校求职案例标准叙事：痛点洞察 → 手绘发散 → 形态推演 → 内部工程 → 场景落地。',
          en: 'World-leading ID school case-study arc: Ethnography → Sketches → Form iteration → Internal DFM → Context.',
        },
      },
      {
        name: 'Awwwards Portfolio Curated Collection',
        url: 'https://www.awwwards.com/websites/portfolio/',
        tag: 'Web Craft & Motion',
        desc: {
          zh: '研究顶级创意作品集的微交互节奏、平滑滚动阻尼与大图预加载体验。',
          en: 'Study micro-interactions, responsive editorial grids, and WebGL canvas integration.',
        },
      },
    ],
    github: [
      {
        name: 'withastro/astro & withastro/action',
        url: 'https://github.com/withastro/astro',
        tag: 'Zero-JS Static Core',
        desc: {
          zh: '内容优先的现代静态站点生成器，默认零冗余 JS，原生支持中英 i18n 路由与 GitHub Pages 自动部署。',
          en: 'Content-first static framework shipping zero unnecessary JS, native i18n, and 1-click GitHub Pages CI.',
        },
      },
      {
        name: 'mrdoob/three.js (GLTFLoader + RoomEnvironment)',
        url: 'https://github.com/mrdoob/three.js',
        tag: 'Interactive 3D Engine',
        desc: {
          zh: '读取 Blender 导出的 GLB 自定义元数据，在浏览器内实现 60fps 自由检视、白模/线框切换与实时爆炸拆解。',
          en: 'Reads custom GLB userData from Blender to drive 60fps orbit inspection, clay/wireframe modes, and live explode.',
        },
      },
      {
        name: 'google/model-viewer',
        url: 'https://github.com/google/model-viewer',
        tag: 'WebXR / AR Component',
        desc: {
          zh: 'Google 开源声明式 3D Web 组件，一行标签支持移动端 AR 桌面摆放预览与无障碍热点标注。',
          en: 'Declarative web component supporting mobile AR placement on real desks and 3D annotations.',
        },
      },
      {
        name: 'darkroomengineering/lenis & BracoZS/astro-starter-portfolio',
        url: 'https://github.com/darkroomengineering/lenis',
        tag: 'Smooth UX & Grid',
        desc: {
          zh: '瑞士极简排版模板与丝滑惯性滚动参考，提升长篇案例阅读的沉浸感。',
          en: 'Swiss minimalist portfolio architecture and smooth inertial scrolling references.',
        },
      },
    ],
    skills: [
      {
        name: '2-Minute Hiring Manager Scan Optimization · 招聘官两分钟扫读法则',
        url: 'https://www.core77.com',
        tag: 'Career Portfolio Skill',
        desc: {
          zh: '精选 3–4 个深度完整项目（重过程与取舍逻辑而非堆砌纯效果图），配齐中英双语切换与可打印 PDF 作品摘要。',
          en: 'Curate 3–4 deep projects showing why alternatives were rejected, backed by interactive 3D + printable PDF.',
        },
      },
      {
        name: 'W3C 中文排版需求 (CLREQ) 中英混排规范',
        url: 'https://www.w3.org/TR/clreq/',
        tag: 'Typography Craft',
        desc: {
          zh: '中文行高 1.72、行宽控制在 28–36 字、禁用中文斜体、参数与尺寸统一使用等宽字体对齐。',
          en: 'Pair Inter + Noto Sans SC at 1.72 line-height, avoid CJK italics, and set dimensions in tabular monospace.',
        },
      },
    ],
    aesthetics: [
      {
        name: '《Grid Systems in Graphic Design》Josef Müller-Brockmann',
        url: 'https://practicaltypography.com',
        tag: 'Layout Foundation',
        desc: {
          zh: '瑞士国际主义 12 栏模数网格与理性信息层级，让复杂爆炸图、三视图与色板井然有序。',
          en: '12-column Swiss modular grid keeping complex BOM tables, orthographic drawings, and CMF swatches calm.',
        },
      },
    ],
  },
];

export interface WeekPlan {
  weeks: string;
  phase: BiText;
  reading: BiText;
  practice: BiText;
}

export const TWELVE_WEEK_PLAN: WeekPlan[] = [
  {
    weeks: 'W01 – W02',
    phase: { zh: '无意识行为观察与问题定义', en: 'Behavioral Observation & Briefs' },
    reading: { zh: '深泽直人《Naoto Fukasawa》(Phaidon)、《Super Normal》', en: 'Naoto Fukasawa (Phaidon), Super Normal' },
    practice: { zh: '随身拍摄 50 张人们下意识放置/倚靠/抓握器物的瞬间，写出 5 份“洞察→行为→原型”设计简报。', en: 'Photograph 50 unconscious everyday gestures and draft 5 one-page Insight → Behavior → Archetype briefs.' },
  },
  {
    weeks: 'W03 – W04',
    phase: { zh: '设计原则与日本「白/空」美学', en: 'Design Principles & Japanese "Ma"' },
    reading: { zh: '原研哉《设计中的设计》《白》、Dieter Rams 十原则', en: 'Kenya Hara Designing Design & White; Rams 10 Principles' },
    practice: { zh: '用 Rams 十原则拆解身边 10 件小家电，找出冗余装饰并重画“删减到恰到好处”的版本。', en: 'Audit 10 home appliances against Rams’ 10 principles and redraw stripped-back archetypes.' },
  },
  {
    weeks: 'W05 – W06',
    phase: { zh: '产品透视手绘与截面线表达', en: 'Perspective Sketching & Contour Lines' },
    reading: { zh: 'Koos Eissen《Sketching: The Basics》、sketch-a-day', en: 'Koos Eissen Sketching: The Basics & Spencer Nugent' },
    practice: { zh: '每日 1 页徒手椭圆、方体倒角切分与截面轮廓线（Contour），30 分钟内快速表达 4 个方案变体。', en: '1 page/day of minor-axis ellipses, filleted blocks, and contour sections; 4 concept variations in 30 mins.' },
  },
  {
    weeks: 'W07 – W08',
    phase: { zh: '超椭圆曲率、圆角阶梯与参数化建模', en: 'Superellipse Surfacing & Parametric CAD' },
    reading: { zh: 'Scott Robertson《How to Draw》、Blender bpy / build123d 文档', en: 'Scott Robertson How to Draw; Blender bpy & build123d docs' },
    practice: { zh: '同一款产品建立 A/B/C/D 四组比例白模，练习 0.8–1.8 mm 分模阴影槽与内部元器件合理堆叠。', en: 'Model 4 proportion clay studies for one object, mastering 0.8–1.8 mm shadow gaps and internal PCB/coil fit.' },
  },
  {
    weeks: 'W09 – W10',
    phase: { zh: 'CMF 真实工艺与博物馆经典精析', en: 'CMF Craft & Museum Archive Study' },
    reading: { zh: 'Liliana Becerra《CMF Design》、G-Mark Best 100、MoMA / Cooper Hewitt 藏品库', en: 'CMF Design (Becerra), G-Mark Best 100, MoMA & Cooper Hewitt' },
    practice: { zh: '为每件作品建立不超过“2 主材 + 1 点缀”的 3 套配色，校对线性空间反照率与微凹凸粗糙度。', en: 'Design 3 colorways per product ("max 2 materials + 1 witness accent") with calibrated linear roughness.' },
  },
  {
    weeks: 'W11 – W12',
    phase: { zh: '影棚光追临摹与双语交互作品集收官', en: 'Photo-Match Studio CGI & WebGL Portfolio' },
    reading: { zh: 'Josef Müller-Brockmann《Grid Systems》、W3C 中文排版需求', en: 'Müller-Brockmann Grid Systems & W3C CLREQ' },
    practice: { zh: '完成 1:1 实拍照片临摹打光训练，导出带爆炸元数据的 GLB，上线中英双语 Astro 站与求职 PDF。', en: 'Complete 1:1 photo-match lighting calibration, export exploded GLBs, and ship bilingual Astro site + PDF.' },
  },
];
