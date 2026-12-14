<div align="center">

# shijianjs

[English](https://github.com/shijianjs/shijianjs/blob/main/README.md) | [简体中文](https://github.com/shijianjs/shijianjs/blob/main/README.zh-CN.md)

用 Rust 写 DuckDB 扩展，给 npm 包写 Kotlin/JS wrapper，顺手做了几个思源笔记插件。

[![Rust](https://img.shields.io/badge/Rust-000?logo=rust&logoColor=white)](https://github.com/shijianjs?tab=repositories&q=duckfn)
[![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?logo=kotlin&logoColor=white)](https://github.com/shijianjs?tab=repositories&q=ktjs)
[![DuckDB](https://img.shields.io/badge/DuckDB-FFF100?logo=duckdb&logoColor=black)](https://github.com/shijianjs?tab=repositories&q=duckfn)
[![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)](https://github.com/shijianjs?tab=repositories&q=siyuan)

<sub>鼠标悬浮卡片上的 info 图标可看一句话简介。</sub>

</div>

## DuckDB 扩展

<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://cdn.jsdelivr.net/gh/shijianjs/duckfn@main/docs/static/img/duckfn-logo.svg" width="32" height="32" align="left" alt="duckfn logo">
<div><a href="https://github.com/shijianjs/duckfn"><b>duckfn</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="用纯 Rust 写 DuckDB 扩展，不用 C++。" alt="about duckfn"> <a href="https://github.com/shijianjs/duckfn/stargazers"><img src="https://img.shields.io/github/stars/shijianjs/duckfn?style=flat" alt="stars"></a> <a href="https://github.com/shijianjs/duckfn"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a> <a href="https://shijianjs.github.io/duckfn/"><img src="https://img.shields.io/badge/%E6%96%87%E6%A1%A3-2ea44f" alt="docs"></a> <a href="https://crates.io/crates/duckfn"><img src="https://img.shields.io/badge/crates.io-e6522c?logo=rust&logoColor=white" alt="crates.io"></a></div>
</td>
</tr>
</table>
<img src="https://api.iconify.design/mdi/square.svg?color=transparent&height=16" width="8" height="16" align="left" alt="">
<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://cdn.jsdelivr.net/gh/shijianjs/duckfn-kuva@main/docs/static/img/logo.svg" width="32" height="32" align="left" alt="duckfn-kuva logo">
<div><a href="https://github.com/shijianjs/duckfn-kuva"><b>duckfn-kuva</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="一条 SQL 出一张 SVG 统计图，统计语义类似 seaborn / ggplot2，不需要 Python 或 R 环境。" alt="about duckfn-kuva"> <a href="https://github.com/shijianjs/duckfn-kuva"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a> <a href="https://shijianjs.github.io/duckfn-kuva/"><img src="https://img.shields.io/badge/%E6%96%87%E6%A1%A3-2ea44f" alt="docs"></a></div>
</td>
</tr>
</table>
<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://cdn.jsdelivr.net/gh/shijianjs/duckfn-palette@main/docs/static/img/logo.svg" width="32" height="32" align="left" alt="duckfn-palette logo">
<div><a href="https://github.com/shijianjs/duckfn-palette"><b>duckfn-palette</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="160 个颜色函数：44 个色彩空间、CSS Color Level 4、d3 调色板。" alt="about duckfn-palette"> <a href="https://github.com/shijianjs/duckfn-palette"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a> <a href="https://shijianjs.github.io/duckfn-palette/"><img src="https://img.shields.io/badge/%E6%96%87%E6%A1%A3-2ea44f" alt="docs"></a></div>
</td>
</tr>
</table>
<img src="https://api.iconify.design/mdi/square.svg?color=transparent&height=16" width="8" height="16" align="left" alt="">
<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://cdn.jsdelivr.net/gh/shijianjs/duckfn-statrs@main/docs/static/img/logo.svg" width="32" height="32" align="left" alt="duckfn-statrs logo">
<div><a href="https://github.com/shijianjs/duckfn-statrs"><b>duckfn-statrs</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="把 statrs 搬进 SQL：描述统计、分布、抽样、假设检验、特殊函数。" alt="about duckfn-statrs"> <a href="https://github.com/shijianjs/duckfn-statrs/stargazers"><img src="https://img.shields.io/github/stars/shijianjs/duckfn-statrs?style=flat" alt="stars"></a> <a href="https://github.com/shijianjs/duckfn-statrs"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a> <a href="https://shijianjs.github.io/duckfn-statrs/"><img src="https://img.shields.io/badge/%E6%96%87%E6%A1%A3-2ea44f" alt="docs"></a></div>
</td>
</tr>
</table>
<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://cdn.jsdelivr.net/gh/shijianjs/duckfn-quantstats@main/docs/static/img/logo.svg" width="32" height="32" align="left" alt="duckfn-quantstats logo">
<div><a href="https://github.com/shijianjs/duckfn-quantstats"><b>duckfn-quantstats</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="quantstats-rs 的 SQL 版，用来算量化回测指标。" alt="about duckfn-quantstats"> <a href="https://github.com/shijianjs/duckfn-quantstats/stargazers"><img src="https://img.shields.io/github/stars/shijianjs/duckfn-quantstats?style=flat" alt="stars"></a> <a href="https://github.com/shijianjs/duckfn-quantstats"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a> <a href="https://shijianjs.github.io/duckfn-quantstats/"><img src="https://img.shields.io/badge/%E6%96%87%E6%A1%A3-2ea44f" alt="docs"></a></div>
</td>
</tr>
</table>
<img src="https://api.iconify.design/mdi/square.svg?color=transparent&height=16" width="8" height="16" align="left" alt="">
<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://cdn.jsdelivr.net/gh/shijianjs/duckfn-open@main/docs/static/img/logo.svg" width="32" height="32" align="left" alt="duckfn-open logo">
<div><a href="https://github.com/shijianjs/duckfn-open"><b>duckfn-open</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="在 SQL 里打开路径、URL 或查询结果，另有文件名清洗函数。" alt="about duckfn-open"> <a href="https://github.com/shijianjs/duckfn-open/stargazers"><img src="https://img.shields.io/github/stars/shijianjs/duckfn-open?style=flat" alt="stars"></a> <a href="https://github.com/shijianjs/duckfn-open"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a> <a href="https://shijianjs.github.io/duckfn-open/"><img src="https://img.shields.io/badge/%E6%96%87%E6%A1%A3-2ea44f" alt="docs"></a></div>
</td>
</tr>
</table>
<br clear="all">

## Kotlin/JS 包装

<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://cdn.jsdelivr.net/gh/shijianjs/ktjs-vaadin@main/docs/src/jsMain/resources/static/img/ktjs-vaadin-logo.svg" width="32" height="32" align="left" alt="ktjs-vaadin logo">
<div><a href="https://github.com/shijianjs/ktjs-vaadin"><b>ktjs-vaadin</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="Vaadin 免费 Web Components 的 Kotlin 封装：65 个 npm 包、92 个自定义元素。" alt="about ktjs-vaadin"> <a href="https://github.com/shijianjs/ktjs-vaadin"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a> <a href="https://shijianjs.github.io/ktjs-vaadin/"><img src="https://img.shields.io/badge/%E6%BC%94%E7%A4%BA-8957e5" alt="demo"></a></div>
</td>
</tr>
</table>
<img src="https://api.iconify.design/mdi/square.svg?color=transparent&height=16" width="8" height="16" align="left" alt="">
<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://cdn.jsdelivr.net/gh/shijianjs/ktjs-echarts@main/docs/src/jsMain/resources/static/img/ktjs-echarts-logo.svg" width="32" height="32" align="left" alt="ktjs-echarts logo">
<div><a href="https://github.com/shijianjs/ktjs-echarts"><b>ktjs-echarts</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="echarts 生态的 Kotlin/JS wrapper，另有 ECharts option 的 multiplatform 数据模型。" alt="about ktjs-echarts"> <a href="https://github.com/shijianjs/ktjs-echarts"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a> <a href="https://shijianjs.github.io/ktjs-echarts/"><img src="https://img.shields.io/badge/%E6%BC%94%E7%A4%BA-8957e5" alt="demo"></a> <a href="https://shijianjs.github.io/ktjs-echarts/api/"><img src="https://img.shields.io/badge/API-0969da" alt="API"></a></div>
</td>
</tr>
</table>
<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://cdn.jsdelivr.net/gh/shijianjs/ktjs-iconify@master/docs/src/jsMain/resources/static/img/ktjs-iconify-logo.svg" width="32" height="32" align="left" alt="ktjs-iconify logo">
<div><a href="https://github.com/shijianjs/ktjs-iconify"><b>ktjs-iconify</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="Iconify 生态（types / utils / tools / iconify-icon）的 Kotlin/JS wrapper。" alt="about ktjs-iconify"> <a href="https://github.com/shijianjs/ktjs-iconify"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a></div>
</td>
</tr>
</table>
<br clear="all">

## 思源笔记插件

<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://cdn.jsdelivr.net/gh/shijianjs/siyuan-plugin-markmap-view@main/icon.png" width="32" height="32" align="left" alt="siyuan-plugin-markmap-view logo">
<div><a href="https://github.com/shijianjs/siyuan-plugin-markmap-view"><b>siyuan-plugin-markmap-view</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="把当前笔记用思维导图展示。" alt="about siyuan-plugin-markmap-view"> <a href="https://github.com/shijianjs/siyuan-plugin-markmap-view/stargazers"><img src="https://img.shields.io/github/stars/shijianjs/siyuan-plugin-markmap-view?style=flat" alt="stars"></a> <a href="https://github.com/shijianjs/siyuan-plugin-markmap-view"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a></div>
</td>
</tr>
</table>
<img src="https://api.iconify.design/mdi/square.svg?color=transparent&height=16" width="8" height="16" align="left" alt="">
<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://cdn.jsdelivr.net/gh/shijianjs/siyuan-plugin-iconify-emoji@main/icon.png" width="32" height="32" align="left" alt="siyuan-plugin-iconify-emoji logo">
<div><a href="https://github.com/shijianjs/siyuan-plugin-iconify-emoji"><b>siyuan-plugin-iconify-emoji</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="在思源 emoji 面板里用 Iconify 的 20 万+ 图标。" alt="about siyuan-plugin-iconify-emoji"> <a href="https://github.com/shijianjs/siyuan-plugin-iconify-emoji/stargazers"><img src="https://img.shields.io/github/stars/shijianjs/siyuan-plugin-iconify-emoji?style=flat" alt="stars"></a> <a href="https://github.com/shijianjs/siyuan-plugin-iconify-emoji"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a></div>
</td>
</tr>
</table>
<br clear="all">

## 自用工具

<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://api.iconify.design/mdi/github.svg?color=%238b949e&height=36" width="32" height="32" align="left" alt="GitHub logo">
<div><a href="https://github.com/shijianjs/maven-central-publishing"><b>maven-central-publishing</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="自用的发布中枢：几个项目的归档登记到一处，去重后合并成一次 Maven Central 部署，不负责编译。" alt="about maven-central-publishing"> <a href="https://github.com/shijianjs/maven-central-publishing"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a></div>
</td>
</tr>
</table>
<img src="https://api.iconify.design/mdi/square.svg?color=transparent&height=16" width="8" height="16" align="left" alt="">
<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://api.iconify.design/mdi/github.svg?color=%238b949e&height=36" width="32" height="32" align="left" alt="GitHub logo">
<div><a href="https://github.com/shijianjs/dev-agent-skills"><b>dev-agent-skills</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="自用的 Agent Skills 集合，npx skills add shijianjs/dev-agent-skills 安装。" alt="about dev-agent-skills"> <a href="https://github.com/shijianjs/dev-agent-skills"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a></div>
</td>
</tr>
</table>
<table align="left">
<tr>
<td width="380" valign="top">
<img src="https://api.iconify.design/mdi/github.svg?color=%238b949e&height=36" width="32" height="32" align="left" alt="GitHub logo">
<div><a href="https://github.com/shijianjs/userscripts"><b>userscripts</b></a></div>
<div><img src="https://api.iconify.design/mdi/information-outline.svg?color=%238b949e&height=16" height="16" title="自用的油猴脚本和 Stylus 样式，带 Playwright 验证用例。" alt="about userscripts"> <a href="https://github.com/shijianjs/userscripts"><img src="https://img.shields.io/badge/repo-181717?logo=github&logoColor=white" alt="repo"></a></div>
</td>
</tr>
</table>
<br clear="all">
