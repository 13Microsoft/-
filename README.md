# 工程制图实验项目（电气技术）

依据用户提供的《工程制图实验报告5个》整理，包含五项实验报告、识图核对笔记，以及可重新生成的齿轮 SVG 示意图。

## 实验清单
1. 绘制平面图形：手柄
2. 绘制组合体的三视图
3. 机件综合表达方法（压紧杆）
4. 直齿圆柱齿轮的绘制（m=3，z=25）
5. 识读典型零件图与装配图（轴套、齿轮轴）

## 目录
- `reports/实验报告汇总.md`：五项实验报告正文
- `reports/实验数据与识图答案.md`：可确认的数据、识图结论及待核对项
- `src/generate_gear.py`：齿轮参数计算与 SVG 生成脚本
- `drawings/spur_gear_m3_z25.svg`：生成的齿轮示意图
- `source-material/原始实验报告说明.md`：来源页码说明

## 运行
仅使用 Python 标准库：
```bash
python src/generate_gear.py
```
SVG 可用浏览器、Inkscape 或矢量绘图软件打开。

## 实验四齿轮参数
采用标准全齿高制、压力角 20°：
- 分度圆直径 d=mz=75 mm
- 齿顶圆直径 da=m(z+2)=81 mm
- 齿根圆直径 df=m(z−2.5)=67.5 mm
- 齿顶高 ha=m=3 mm；齿根高 hf=1.25m=3.75 mm
- 全齿高 h=2.25m=6.75 mm；齿距 p=πm≈9.425 mm
- 基圆直径 db=d cos20°≈70.477 mm

## 注意
原报告中部分尺寸、公差和课堂判断题依赖高清图样或教师讲解。项目对无法可靠辨认的项目明确标注待核对，不编造数据。实验五齿轮轴图样参数为 m=2.5、z=21、α=20°，与实验四的 m=3、z=25 是不同图样，不可混用。

提交前请补充本人姓名、学号、实验日期，并按教师要求补充正式工程图。该项目是实验资料整理和数字化示意，不替代真实实验操作或教师批阅。

## 上传 GitHub
```bash
git init
git add .
git commit -m "Complete engineering drawing lab reports"
git branch -M main
git remote add origin https://github.com/<你的用户名>/<仓库名>.git
git push -u origin main
```
