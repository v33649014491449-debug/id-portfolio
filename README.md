# 日常の輪郭 · Outlines of Everyday — Industrial Product Design Portfolio

一套受深泽直人 **「Without Thought（无意识设计）」** 与 Jasper Morrison **「Super Normal」** 启发的端到端工业产品设计求职作品集工程：从 **Blender 4.5 Python 参数化曲面建模**、**内部 BOM 结构爆炸堆叠**、**Principled BSDF v2 光追渲染（Cycles OptiX + AgX）**，到 **中英双语 Astro + Three.js 实时三维拆解交互网站**。

---

## 1. 目录结构

```text
id-portfolio/
├── .agents/skills/industrial-design-portfolio/SKILL.md  # 可复用工业设计 Agent Skill
├── .github/workflows/deploy.yml                         # GitHub Pages 一键自动化部署
├── vercel.json                                          # Vercel 零配置部署描述
├── blender/
│   ├── lib/core.py          # 参数化几何生成器、sRGB->Linear 校准材质库、4.5:1 影棚布光与 GLB 导出器
│   ├── build.py             # 11 类镜头全自动渲染与 GLB 批处理调度脚本
│   └── products/
│       ├── tsuki.py         # 01 月 TSUKI · 倾角月相无线充电台灯（家居照明）
│       ├── kiri.py          # 02 霧 KIRI  · 直注水超声波香薰加湿器（环境电器）
│       ├── hibiki.py        # 03 響 HIBIKI· 玄关挂桩随身蓝牙音箱（消费电子音频）
│       └── ishi.py          # 04 石 ISHI  ·「镇纸」双路 Qi2 无线充电座与专注计时石（桌面电子）
├── renders/                 # 60 张 2400px 影棚主图/夜光/场景/微距/爆炸/白模推演/手绘草图/三视图
├── models/                  # 4 个携带内部零件爆炸向量 (userData) 的轻量化 .glb 模型
├── scripts/sync_assets.py   # 同步 renders/ 与 models/ 至 site/public/
└── site/                    # Astro v5 + Three.js 中英双语静态求职网站（14 个静态路由页）
```

---

## 2. 本地运行与重渲染命令

### 启动网站预览
```powershell
Set-Location "c:\Users\24478\Desktop\gemini\AI\id-portfolio\site"
npm.cmd run dev       # 开发热更新: http://localhost:4321/
npm.cmd run build     # 静态生产构建 -> site/dist/
npm.cmd run preview   # 预览生产包
```

### 重新参数化建模并光追渲染任一产品
```powershell
$blender = "C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"

# 渲染单款产品全部 11 组镜头 + 导出 GLB（tsuki / kiri / hibiki / ishi）
& $blender -b --factory-startup --python "c:\Users\24478\Desktop\gemini\AI\id-portfolio\blender\build.py" -- tsuki all

# 仅快速打样主图与爆炸图（低采样加速验证）
& $blender -b --factory-startup --python "c:\Users\24478\Desktop\gemini\AI\id-portfolio\blender\build.py" -- kiri hero,exploded --samples 48 --pct 50

# 同步产物至前端 public 目录
python "c:\Users\24478\Desktop\gemini\AI\id-portfolio\scripts\sync_assets.py"
```

---

## 3. 如何维护并部署作品集

1. **导出项目速览 PDF**：
   - 启动网站访问 `/resume`（中文）或 `/en/resume`（英文；保留旧路径兼容入口），点击右上角 **「打印 / 导出 PDF 作品集简册」** 即可生成项目速览 PDF。此路线不发布个人履历、学历或联系方式。
2. **接入 Rhino / SolidWorks / Fusion / Plasticity 模型**：
   - 将你的 STEP/OBJ 导入 Blender，为每个子零件添加自定义属性 `part`（字符串）与 `explode`（毫米偏移值，内部零件可附加 `internal = True`），使用 `core.export_glb` 导出 `.glb` 放入 `site/public/models/<slug>.glb`，并在 `site/public/renders/<slug>/` 放置对应渲染图、在 `site/src/data/products.ts` 更新文案即可自动获得全套案例页与实时 3D 爆炸台。
3. **上线部署**：
   - **Vercel**：导入仓库即可自动识别根目录 `vercel.json` 完成构建发布。
   - **GitHub Pages**：推送到 GitHub `main` 分支后，在仓库 `Settings -> Pages -> Source` 选择 `GitHub Actions`，再于 Actions 中手动运行 `Deploy Industrial Design Portfolio to GitHub Pages` 工作流（当前为 workflow_dispatch）（若部署在子路径 `/<repo>`，只需在 `site/astro.config.mjs` 中取消注释/添加 `base: '/<repo>'`）。
