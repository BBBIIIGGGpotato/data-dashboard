# 数据分析看板

基于 **Streamlit** 构建的自适应数据分析 Web 应用。一行代码接入 Kaggle 数据集，自动识别列类型，动态生成交互式图表 —— 换数据集不用改任何代码。

## 功能

- **一键接入 Kaggle** — 改一行代码换数据集，自动通过 kagglehub 下载
- **自适应界面** — 自动识别数值列、分类列、日期列
- **交互式筛选** — 侧边栏分类筛选 + 日期范围选择
- **多种图表** — 柱状图、折线图（趋势）、散点图、饼图
- **数据浏览** — 可排序数据表格、汇总统计

## 快速开始

```bash
git clone https://github.com/BBBIIIGGGpotato/data-dashboard.git
cd data-dashboard
pip install -r requirements.txt
streamlit run app.py
```

浏览器打开 `http://localhost:8501`

## 怎么换数据集

改 `app.py` 第 9 行：

```python
KAGGLE_DATASET = "shivamb/netflix-shows"   # ← 改这里
```

去 [Kaggle](https://www.kaggle.com/datasets) 搜数据集，把 URL 里的 `作者名/数据集名` 抄过来就行。

| 数据集 | 配置 |
|---|---|
| Netflix 电影电视 | `shivamb/netflix-shows` |
| 视频游戏销量 | `gregorut/videogamesales` |
| Spotify 音乐 | `yamqwe/spotify-dataset-1921200-600k` |
| 纽约 Airbnb 租房 | `dgomonov/new-york-city-airbnb-open-data` |
| 气象数据 | `alionsss/mst-weather` |

标题、图表、筛选器全部自动适配，不需要改其他代码。

## 技术栈

| 分类 | 工具 |
|---|---|
| 框架 | Streamlit |
| 数据处理 | pandas、NumPy |
| 可视化 | Matplotlib |
| 数据源 | kagglehub |
| 语言 | Python 3.11 |

## 项目结构

```
data-dashboard/
  app.py              # 主程序（单文件，完全自包含）
  requirements.txt    # 依赖
  .gitignore
```

## 开源协议

MIT
